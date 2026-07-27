# lola · motor de datos

Servicio que scrapea Spotify y expone los datos a Lovable.
Primer test: Techy Fatule.

## Subirlo a Render (gratis, 5 min)

1. Entra en https://render.com y crea cuenta (con GitHub o email).
2. Sube esta carpeta a un repositorio nuevo de GitHub
   (o usa "Deploy from Git"). Si no usas GitHub, en Render:
   New + > Web Service > "Public Git repository" no aplica;
   lo más fácil es subir la carpeta a un repo tuyo.
3. En Render: New + > Web Service > conecta el repo.
4. Render detecta el render.yaml solo. Si pregunta:
   - Runtime: Python
   - Build:  pip install -r requirements.txt
   - Start:  uvicorn main:app --host 0.0.0.0 --port $PORT
   - Plan:   Free
5. Create Web Service. En 2-3 min te da una URL tipo
   https://lola-xxxx.onrender.com

## Comprobar que vive
Abre en el navegador:
   https://lola-xxxx.onrender.com/         -> {"lola":"viva"}
   https://lola-xxxx.onrender.com/techy    -> datos reales de Techy

## Que Lovable lo use
En Lovable, en vez de datos fijos, llama a:
   https://lola-xxxx.onrender.com/techy
y pinta lo que devuelve.

Nota: el plan free de Render "se duerme" tras 15 min sin uso;
la primera llamada tras dormir tarda ~30s en despertar. Normal.
