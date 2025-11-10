from fastapi import FastAPI

from kavak.ai_agent.interfaces.whatsapp.whatsapp_twilio_response import whatsapp_router


app = FastAPI()
app.include_router(whatsapp_router)
