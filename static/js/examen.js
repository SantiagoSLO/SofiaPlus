// Específico para el examen

let tiempoLimite = 0;
let tiempoRestante = 0;

function inicializarExamen() {
    tiempoLimite = parseInt(document.querySelector('[data-tiempo-limite]')?.dataset.tiempoLimite) || 3600;
    tiempoRestante = tiempoLimite;
    
    iniciarTemporizador();
}

function iniciarTemporizador() {
    const intervalo = setInterval(() => {
        tiempoRestante--;
        actualizarTemporizador();
        
        if (tiempoRestante <= 0) {
            clearInterval(intervalo);
            finalizarExamen();
        }
    }, 1000);
}

function actualizarTemporizador() {
    const horas = Math.floor(tiempoRestante / 3600).toString().padStart(2, '0');
    const minutos = Math.floor((tiempoRestante % 3600) / 60).toString().padStart(2, '0');
    const segundos = (tiempoRestante % 60).toString().padStart(2, '0');
    
    const timerElement = document.getElementById('timer');
    if (timerElement) {
        timerElement.textContent = `${horas}:${minutos}:${segundos}`;
        
        // Cambiar color cuando falten menos de 5 minutos
        if (tiempoRestante < 300) {
            timerElement.style.color = '#dc3545';
            timerElement.classList.add('animate__animated', 'animate__pulse');
        }
    }
}

function finalizarExamen() {
    // Cambiar automáticamente a finalizar
    const form = document.querySelector('form[action*="finalizar"]');
    if (form) {
        form.submit();
    }
}

function guardarRespuesta(preguntaId, opcionId) {
    const csrftoken = document.querySelector('[name=csrfmiddlewaretoken]').value;
    
    fetch('guardar-respuesta/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'X-CSRFToken': csrftoken,
            'X-Requested-With': 'XMLHttpRequest'
        },
        body: JSON.stringify({
            pregunta_id: preguntaId,
            opcion_id: opcionId
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            console.log('Respuesta guardada:', data.mensaje);
        }
    })
    .catch(error => console.error('Error:', error));
}

// Inicializar cuando el documento esté listo
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', inicializarExamen);
} else {
    inicializarExamen();
}
