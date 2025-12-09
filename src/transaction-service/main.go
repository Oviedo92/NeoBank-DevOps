package main

import (
    "fmt"
    "net/http"
)

func handler(w http.ResponseWriter, r *http.Request) {
    // ⬇️ ESTA ES LA LÍNEA QUE TE FALTA Y QUE ARREGLA EL ERROR ⬇️
    w.Header().Set("Access-Control-Allow-Origin", "*")

    // Devolvemos el JSON
    fmt.Fprintf(w, "{\"status\": \"Transaccion Exitosa\", \"id\": \"TX-999\", \"monto\": 500}")
}

func main() {
    http.HandleFunc("/transferir", handler)
    fmt.Println("Transaction Service en puerto 8080")
    http.ListenAndServe(":8080", nil)
}

