FROM golang:1.19-alpine
WORKDIR /app

# Copiamos el código
COPY main.go .

# --- LA SOLUCIÓN ---
# Inicializamos el módulo de Go (Esto crea el go.mod automáticamente)
RUN go mod init transaction-service

# Ahora sí compilamos
RUN go build -o main .

CMD ["./main"]
EXPOSE 8080
