# Private Networking Capstone: Cleanup

```bash
mv .env.public .env
az group delete --name rg-ai-labs-private --yes
```
When you have finished the course, delete `rg-ai-labs` as well and purge both Foundry resources as described in [module 01](../../01-foundry-foundation-setup/lab/cleanup.md).
