document.addEventListener('DOMContentLoaded', () => {
    const clienteForm = document.getElementById('registro-cliente');
    const comercioForm = document.getElementById('registro-comercio');

    const validarEmail = (email) => {
        const dominiosPermitidos = ['gmail.com', 'hotmail.com', 'outlook.com', 'msn.com', 'yahoo.com', 'empresa.cl'];
        const partes = email.split('@');
        return partes.length === 2 && dominiosPermitidos.includes(partes[1].toLowerCase());
    };

    const validarUsuario = (value) => /^[A-Za-z]{3,}$/.test(value);
    const validarRut = (value) => {
        const rut = value.replace(/[^0-9kK]+/g, '').toUpperCase();
        if (rut.length < 2) return false;
        const cuerpo = rut.slice(0, -1);
        const dv = rut.slice(-1);
        let suma = 0;
        let factor = 2;
        for (let i = cuerpo.length - 1; i >= 0; i--) {
            suma += parseInt(cuerpo[i], 10) * factor;
            factor = factor === 7 ? 2 : factor + 1;
        }
        let dvCalculado = 11 - (suma % 11);
        dvCalculado = dvCalculado === 10 ? 'K' : dvCalculado === 11 ? '0' : dvCalculado.toString();
        return dvCalculado === dv;
    };

    const validarInput = (element, valido) => {
        if (!element) return;
        element.classList.toggle('is-valid', valido);
        element.classList.toggle('is-invalid', !valido);
    };

    const eventoValidacion = (event) => {
        const field = event.target;
        if (field.name === 'email') validarInput(field, validarEmail(field.value));
        if (field.name === 'username') validarInput(field, validarUsuario(field.value));
        if (field.name === 'rut') validarInput(field, validarRut(field.value));
    };

    [clienteForm, comercioForm].forEach(form => {
        if (!form) return;
        form.querySelectorAll('input[name="email"], input[name="username"], input[name="rut"]').forEach(input => {
            input.addEventListener('input', eventoValidacion);
        });
    });
});
