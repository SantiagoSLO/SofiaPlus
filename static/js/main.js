/* Main JavaScript */

document.addEventListener('DOMContentLoaded', function() {
    // Validación de formularios
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            // Validación básica del lado del cliente
            if (this.classList.contains('needs-validation')) {
                if (!this.checkValidity()) {
                    e.preventDefault();
                    e.stopPropagation();
                }
                this.classList.add('was-validated');
            }
        });
    });
    
    // Auto-cerrar alertas
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            // No cerramos automáticamente, dejamos que el usuario lo haga
        }, 5000);
    });
    
    // Confirmación en botones de eliminar
    const deleteButtons = document.querySelectorAll('[onclick*="confirm"]');
    deleteButtons.forEach(btn => {
        btn.addEventListener('click', function(e) {
            if (!confirm('¿Está seguro de que desea eliminar este elemento?')) {
                e.preventDefault();
            }
        });
    });
});

// Función para mostrar notificaciones personalizadas
function mostrarNotificacion(mensaje, tipo = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${tipo} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${mensaje}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('main');
    container.insertBefore(alertDiv, container.firstChild);
}

// Función para validar campos
function validarCampo(valor, tipo) {
    switch(tipo) {
        case 'email':
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            return emailRegex.test(valor);
        case 'cedula':
            const cedulaRegex = /^\d{8,12}$/;
            return cedulaRegex.test(valor);
        case 'telefono':
            const telefonoRegex = /^\d{10,}$/;
            return telefonoRegex.test(valor);
        default:
            return valor.trim().length > 0;
    }
}
