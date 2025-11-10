# Configurando y ejecutando el Agente en Whatsapp



### 1 - Instalar Ngrok
Si el agente esta corriendo localmente es necesario disponer de una IP publica para poder recibir los mensajes desde el entorno de pruebas (Sandbox) de Twilio

* [Instalar Ngrok](https://ngrok.com/download)

Una vez instalado, ejecuta `ngrok http 8080`. Esto va generar un túnel y te asiganara una IP publica desde la cual podrás acceder desde internet a tu maquina.


### 2 - Crear cuenta en Twilio
Crea una cuenta en [Twilio](https://www.twilio.com), genera las Keys y configura las variables de entorno

```
TWILIO_ACCOUNT_SID=
TWILIO_AUTH_TOKEN=
TWILIO_WHATSAPP_NUMBER=
```

### 3 - Levantar aplicación
Iniciar la aplicación 

```bash
make agent-run
```

### 4 - Configurar y activar Sandbox

Configurar endpoint para redirigir los mensajes a la aplicación

<p align="center">
    <img src="../img/twilio-sandbox-01.png" >
</p>

Vincular telefono
<p align="center">
    <img src="../img/twilio-sandbox-02.png" >
</p>


### 5 - Listo! - Iniciar conversación desde Whatsapp
<p align="center">
    <img src="../img/whatsapp-chat.png" >
</p>


# 6 - Logs
Puedes ver los logs de cada contenedor desde el dasboard de Docker Desktop

<p align="center">
    <img src="../img/docker-dashboard-logs-whatsapp.png" >
</p>