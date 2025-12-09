package main
import ( "ftm" "net/http")

func handler(w http.ResponseWriter, r *http.Request) {
    // ESTA LÍNEA PERMITE EL ACCESO DESDE EL FRONTEND
    w.Header().Set("Access-Control-Allow-Origin", "*")

    fmt.Fprintf(w, "{\"status\": \"Transaccion Exitosa\", \"id\": \"TX-999\", \"monto\": 500}")
}

func main() {
    http.HandleFunc("/transferir", handler)
    fmt.Println("Transaction Service en puerto 8080")
    http.ListenAndServe(":8080", nil)
}
