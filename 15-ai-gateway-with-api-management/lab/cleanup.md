# AI Gateway with API Management: Cleanup

```bash
az resource delete --ids "$APIM_ID"
unset GATEWAY_KEY
```
Do this today: the gateway is billed whether or not you use it.
