# emaki-video-agent

Agente conversacional de Mistral Studio que genera videos de máximo 30 segundos con Emaki AI mediante su servidor MCP remoto.

## Configuración

- El agente usa `https://emaki-mcp.emaki.deno.net/mcp`.
- La credencial de Emaki se lee de la variable de entorno `EMAKI_AUTH_HEADER`.
- En Mistral Studio, el secret de workspace debe llamarse `emaki_auth_header` y contener el valor completo `Bearer <API key de Emaki>`. No commits el valor ni el archivo `.env`.
- Para ejecutar localmente, configura `MISTRAL_API_KEY` en `.env` o usa `mistral login`.

## Verificación

```bash
mistral agents info
uv run python -m unittest discover -s tests -t .
uv run python -m py_compile main.py
```

## Despliegue

Después de commitear y hacer push, despliega desde este directorio:

```bash
mistral agents deploy . --name emaki-video-agent \
  --secret-binding EMAKI_AUTH_HEADER=secret:workspace:emaki_auth_header
```

El despliegue usa el commit pusheado. El secret se resuelve en tiempo de ejecución como referencia, nunca como valor en el código o la línea de comandos.
