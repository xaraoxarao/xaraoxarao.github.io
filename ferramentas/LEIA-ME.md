# Ferramentas das páginas de cliente

As páginas com senha (Hilton, Benjamin) usam a porta própria em `gate.js`, não o modelo padrão do StaticCrypt.
Recifrar uma página com o StaticCrypt desfaz as correções de acesso e acessibilidade de dezembro de 2026.

- `gate.js`: tela de senha (rótulo, botão "Mostrar senha", sessão só nesta aba, "Lembrar" por cliente, sem chave na URL).
- `xrt.js`: diálogos acessíveis (foco entra, fica e volta) e download dos PDFs protegidos.
- `encrypt.mjs`: cifra páginas e PDFs com a senha do cliente (senha por variável de ambiente, nunca no código).
- `build.py`: aplica as correções às páginas decifradas e gera a versão final.

Os PDFs de cliente ficam cifrados (`.xenc`) e só abrem depois da senha. Nunca publicar PDF aberto na pasta do cliente.
