const express = require('express');
const cors = require('cors'); // 1. Importar librería
const app = express();

// 2. ¡ESTA ES LA LÍNEA MÁGICA!
// Esto le dice al navegador: "Deja entrar a cualquiera (*)"
app.use(cors());

app.get('/', (req, res) => {
    // Simulamos una respuesta de base de datos
    res.json({
        saldo: 50840999,
        moneda: "USD",
        estado: "Activo",
        mensaje: "¡Hola desde el Backend con CORS activado!"
    });
});

app.listen(3000, () => console.log('Wallet Service corriendo en puerto 3000 con CORS activo'));
