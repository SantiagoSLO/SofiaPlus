from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, DetailView
from django.utils import timezone
from django.db.models import Q
from django.http import JsonResponse
from evaluaciones.models import Categoria, Pregunta, Examen, Respuesta, OpcionRespuesta, TipoExamen
from evaluaciones.forms import PreguntaForm, OpcionRespuestaForm
from evaluaciones.utils import generar_examen_aleatorio, calcular_resultados, obtener_desempeño
from evaluaciones.mixins import AdminRequiredMixin, CandidatoRequiredMixin, ExamenDisponibleMixin
from usuarios.permissions import admin_required, candidato_required
import json
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from evaluaciones.forms import EmailForm
from django.conf import settings


# VISTAS DE GESTIÓN DE PREGUNTAS (ADMINISTRADOR)

@admin_required
def lista_preguntas(request):
    """Lista todas las preguntas con filtros"""
    preguntas = Pregunta.objects.select_related('categoria').all()
    
    # Filtros
    categoria_id = request.GET.get('categoria')
    estado = request.GET.get('estado')
    busqueda = request.GET.get('busqueda')
    
    if categoria_id:
        preguntas = preguntas.filter(categoria_id=categoria_id)
    
    if estado == 'activa':
        preguntas = preguntas.filter(activa=True)
    elif estado == 'inactiva':
        preguntas = preguntas.filter(activa=False)
    
    if busqueda:
        preguntas = preguntas.filter(texto__icontains=busqueda)
    
    # Paginación
    from django.core.paginator import Paginator
    paginator = Paginator(preguntas, 20)
    page = request.GET.get('page')
    preguntas = paginator.get_page(page)
    
    contexto = {
        'preguntas': preguntas,
        'categorias': Categoria.objects.all(),
        'categoria_seleccionada': categoria_id,
        'estado_seleccionado': estado,
        'busqueda': busqueda,
    }
    
    return render(request, 'evaluaciones/lista_preguntas.html', contexto)


@admin_required
def crear_pregunta(request):
    """Crear una nueva pregunta"""
    if request.method == 'POST':
        form = PreguntaForm(request.POST)
        if form.is_valid():
            pregunta = form.save()
            
            # Procesar opciones de respuesta
            try:
                opciones_data = json.loads(request.POST.get('opciones_json', '[]'))
            except json.JSONDecodeError:
                opciones_data = []
            
            if len(opciones_data) < 2:
                messages.error(request, 'Debes agregar al menos 2 opciones de respuesta.')
                pregunta.delete()
                return redirect('crear_pregunta')
            
            correctas = 0
            for i, opcion_data in enumerate(opciones_data):
                texto = opcion_data.get('texto', '').strip()
                if not texto:
                    continue
                opcion = OpcionRespuesta.objects.create(
                    pregunta=pregunta,
                    texto=texto,
                    es_correcta=opcion_data.get('es_correcta', False),
                    orden=i
                )
                if opcion.es_correcta:
                    correctas += 1
            
            if correctas != 1:
                messages.error(request, 'Debe haber exactamente una respuesta correcta.')
                pregunta.delete()
                return redirect('crear_pregunta')
            
            messages.success(request, 'Pregunta creada correctamente.')
            return redirect('lista_preguntas')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = PreguntaForm()
    
    contexto = {'form': form, 'es_creacion': True}
    return render(request, 'evaluaciones/crear_editar_pregunta.html', contexto)


@admin_required
def editar_pregunta(request, pk):
    """Editar una pregunta existente"""
    pregunta = get_object_or_404(Pregunta, pk=pk)
    
    if request.method == 'POST':
        form = PreguntaForm(request.POST, instance=pregunta)
        if form.is_valid():
            pregunta = form.save()
            
            # Procesar opciones de respuesta
            try:
                opciones_data = json.loads(request.POST.get('opciones_json', '[]'))
            except json.JSONDecodeError:
                opciones_data = []
            
            if len(opciones_data) < 2:
                messages.error(request, 'Debes agregar al menos 2 opciones de respuesta.')
                return redirect('editar_pregunta', pk=pk)
            
            # Eliminar opciones anteriores
            pregunta.opciones.all().delete()
            
            correctas = 0
            for i, opcion_data in enumerate(opciones_data):
                texto = opcion_data.get('texto', '').strip()
                if not texto:
                    continue
                opcion = OpcionRespuesta.objects.create(
                    pregunta=pregunta,
                    texto=texto,
                    es_correcta=opcion_data.get('es_correcta', False),
                    orden=i
                )
                if opcion.es_correcta:
                    correctas += 1
            
            if correctas != 1:
                messages.error(request, 'Debe haber exactamente una respuesta correcta.')
                return redirect('editar_pregunta', pk=pk)
            
            messages.success(request, 'Pregunta actualizada correctamente.')
            return redirect('lista_preguntas')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = PreguntaForm(instance=pregunta)
    
    contexto = {
        'form': form,
        'pregunta': pregunta,
        'opciones': pregunta.opciones.all(),
        'es_creacion': False
    }
    return render(request, 'evaluaciones/crear_editar_pregunta.html', contexto)


@admin_required
def eliminar_pregunta(request, pk):
    """Eliminar una pregunta"""
    pregunta = get_object_or_404(Pregunta, pk=pk)
    pregunta.delete()
    messages.success(request, 'Pregunta eliminada correctamente.')
    return redirect('lista_preguntas')


@admin_required
def toggle_pregunta(request, pk):
    """Activar/desactivar una pregunta"""
    pregunta = get_object_or_404(Pregunta, pk=pk)
    pregunta.activa = not pregunta.activa
    pregunta.save()
    
    estado = 'activada' if pregunta.activa else 'desactivada'
    messages.success(request, f'Pregunta {estado} correctamente.')
    return redirect('lista_preguntas')


# VISTAS DE EXAMEN (CANDIDATO)

@candidato_required
def inicio_examen(request):
    """Pantalla de selección de tipo de examen"""
    # Obtener tipos de examen activos
    tipos_examen = TipoExamen.objects.filter(activo=True)
    
    # Obtener exámenes del candidato
    examenes_candidato = Examen.objects.filter(candidato=request.user).select_related('tipo_examen')
    
    # Crear un diccionario para saber qué exámenes ya completó
    examenes_completados = {}
    examenes_en_progreso = {}
    
    for examen in examenes_candidato:
        tipo_id = examen.tipo_examen_id
        if examen.completado:
            examenes_completados[tipo_id] = examen
        elif examen.estado == 'en_progreso':
            examenes_en_progreso[tipo_id] = examen
    
    # Calcular intentos restantes por tipo
    for tipo in tipos_examen:
        tipo.intentos_realizados = examenes_candidato.filter(tipo_examen=tipo).count()
        tipo.intentos_restantes = max(0, tipo.intentos_maximos - tipo.intentos_realizados)
        tipo.ya_completado = tipo.id in examenes_completados
        tipo.en_progreso = tipo.id in examenes_en_progreso
        if tipo.en_progreso:
            tipo.examen_en_progreso = examenes_en_progreso[tipo.id]
    
    contexto = {
        'tipos_examen': tipos_examen,
        'examenes_completados': examenes_completados,
    }
    
    return render(request, 'evaluaciones/inicio_examen.html', contexto)


@candidato_required
def iniciar_examen(request, tipo_examen_id=None):
    """Iniciar un nuevo examen de un tipo específico"""
    # Obtener el tipo de examen
    tipo_examen = get_object_or_404(TipoExamen, id=tipo_examen_id, activo=True)
    
    # Verificar si ya tiene un examen en progreso de este tipo
    examen_en_progreso = Examen.objects.filter(
        candidato=request.user,
        tipo_examen=tipo_examen,
        estado='en_progreso'
    ).first()
    
    if examen_en_progreso:
        # Continuar con el examen en progreso
        examen = examen_en_progreso
    else:
        # Verificar si ya completó este tipo de examen el máximo de veces
        examenes_completados = Examen.objects.filter(
            candidato=request.user,
            tipo_examen=tipo_examen,
            completado=True
        ).count()
        
        if examenes_completados >= tipo_examen.intentos_maximos:
            messages.warning(request, f'Ya has alcanzado el máximo de intentos para {tipo_examen.nombre}.')
            return redirect('inicio_examen')
        
        # Crear nuevo examen con el tipo especificado
        examen = generar_examen_aleatorio(request.user, tipo_examen)
        if not examen:
            messages.error(request, 'No hay suficientes preguntas para generar este examen.')
            return redirect('inicio_examen')
    
    # Iniciar cronómetro inmediatamente
    if not examen.fecha_inicio:
        examen.fecha_inicio = timezone.now()
        examen.estado = 'en_progreso'
        examen.save()
    
    # Obtener preguntas del examen
    respuestas = examen.respuestas.select_related('pregunta').all()
    
    contexto = {
        'examen': examen,
        'respuestas': respuestas,
        'tiempo_limite': examen.tiempo_limite,
        'tipo_examen': tipo_examen,
    }
    
    return render(request, 'evaluaciones/examen.html', contexto)


@candidato_required
def guardar_respuesta(request):
    """Guardar la respuesta a una pregunta (AJAX)"""
    if request.method != 'POST' or not request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'error': 'Solicitud inválida'}, status=400)
    
    data = json.loads(request.body)
    pregunta_id = data.get('pregunta_id')
    opcion_id = data.get('opcion_id')
    
    # Obtener el examen en progreso más reciente
    examen = Examen.objects.filter(
        candidato=request.user,
        completado=False,
        estado='en_progreso'
    ).order_by('-fecha_inicio').first()
    
    if not examen:
        return JsonResponse({'error': 'No hay examen en progreso'}, status=400)
    
    respuesta = get_object_or_404(Respuesta, examen=examen, pregunta_id=pregunta_id)
    
    if opcion_id:
        from evaluaciones.models import OpcionRespuesta
        opcion = get_object_or_404(OpcionRespuesta, id=opcion_id)
        respuesta.opcion_seleccionada = opcion
        respuesta.es_correcta = opcion.es_correcta
        respuesta.save()
        
        return JsonResponse({
            'success': True,
            'mensaje': 'Respuesta guardada correctamente'
        })
    
    return JsonResponse({'success': False, 'error': 'Opción no válida'}, status=400)


@candidato_required
def finalizar_examen(request):
    """Finalizar el examen y calcular resultados"""
    if request.method != 'POST':
        return redirect('inicio_examen')
    
    # Obtener el examen en progreso más reciente
    examen = Examen.objects.filter(
        candidato=request.user,
        completado=False,
        estado='en_progreso'
    ).order_by('-fecha_inicio').first()
    
    if not examen:
        messages.warning(request, 'No tienes ningún examen en progreso.')
        return redirect('inicio_examen')
    
    # Calcular resultados
    examen.fecha_fin = timezone.now()
    examen.estado = 'completado'
    examen.completado = True
    examen.calcular_puntaje()
    
    # Actualizar usuario
    request.user.examen_completado = True
    request.user.puntaje_examen = int(examen.porcentaje)
    request.user.fecha_examen = examen.fecha_fin
    request.user.save()
    
    messages.success(request, 'Examen finalizado. Revisa tus resultados.')
    return redirect('resultado_examen_id', examen_id=examen.id)


@candidato_required
def resultado_examen(request, examen_id=None):
    """Ver resultados del examen"""
    if examen_id:
        examen = get_object_or_404(Examen, id=examen_id, candidato=request.user)
    else:
        examen = get_object_or_404(Examen, candidato=request.user)
    
    if not examen.completado:
        messages.warning(request, 'El examen aún no ha sido completado.')
        return redirect('examen')
    
    # Obtener respuestas
    respuestas = examen.respuestas.select_related('pregunta', 'opcion_seleccionada').all()
    
    # Calcular desempeño
    desempeño = obtener_desempeño(examen.porcentaje)
    
    contexto = {
        'examen': examen,
        'respuestas': respuestas,
        'desempeño': desempeño,
    }
    
    return render(request, 'evaluaciones/resultado_examen.html', contexto)


# VISTAS DE RANKING (ADMINISTRADOR)

@admin_required
def ranking_candidatos(request):
    """Tabla de posiciones de candidatos"""
    from django.db.models import F
    from datetime import datetime, timedelta
    
    # Obtener examenes completados
    examenes = Examen.objects.filter(
        completado=True
    ).select_related('candidato').order_by('-puntaje_obtenido', '-fecha_fin')
    
    # Filtros
    busqueda = request.GET.get('busqueda')
    fecha_desde = request.GET.get('fecha_desde')
    fecha_hasta = request.GET.get('fecha_hasta')
    
    if busqueda:
        examenes = examenes.filter(
            Q(candidato__first_name__icontains=busqueda) |
            Q(candidato__last_name__icontains=busqueda) |
            Q(candidato__cedula__icontains=busqueda)
        )
    
    if fecha_desde:
        examenes = examenes.filter(fecha_fin__date__gte=fecha_desde)
    
    if fecha_hasta:
        examenes = examenes.filter(fecha_fin__date__lte=fecha_hasta)
    
    # Paginación
    from django.core.paginator import Paginator
    paginator = Paginator(examenes, 20)
    page = request.GET.get('page')
    examenes = paginator.get_page(page)
    
    contexto = {
        'examenes': examenes,
        'busqueda': busqueda,
        'fecha_desde': fecha_desde,
        'fecha_hasta': fecha_hasta,
    }
    
    return render(request, 'evaluaciones/ranking.html', contexto)


@admin_required
def enviar_correo(request):
    """Formulario simple para enviar un correo con adjunto (admin)"""
    if request.method == 'POST':
        form = EmailForm(request.POST, request.FILES)
        if form.is_valid():
            destinatario = form.cleaned_data['destinatario']
            asunto = form.cleaned_data['asunto']
            mensaje = form.cleaned_data['mensaje']
            archivo = form.cleaned_data.get('archivo')

            cuerpo_html = render_to_string('emails/plantilla_email.html', {
                'asunto': asunto,
                'mensaje': mensaje,
            })

            email = EmailMessage(
                subject=asunto,
                body=cuerpo_html,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[destinatario],
            )
            email.content_subtype = 'html'

            if archivo:
                email.attach(archivo.name, archivo.read(), archivo.content_type)

            try:
                email.send(fail_silently=False)
                messages.success(request, f'Correo enviado a {destinatario}')
            except Exception as e:
                messages.error(request, f'Error al enviar correo: {e}')

            return redirect('enviar_correo')
    else:
        form = EmailForm()

    return render(request, 'evaluaciones/enviar_correo.html', {'form': form})
