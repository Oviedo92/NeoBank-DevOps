const express = require('express');
const cors = require('cors'); // 1. Importar
const app = express();

app.use(cors()); // 2. Permitir acceso

app.get('/perfil', (req, res) => {
    res.json({ id: 1, nombre: "Oviedo", nivel: "Platinum" });
});

app.listen(3001, () => console.log('User Service corriendo en puerto 3001'));
