# Say — Portfólio de projetos

Portfólio público em português para apresentar projetos pessoais de web e Android. Reúne demos interativas, protótipos independentes e repositórios públicos, com escopo e limitações descritos sem atribuir clientes, métricas ou validações não documentados.

## Projetos apresentados
- **Aether Agent:** agente BYOK com interface web, backend Cloudflare e automação local opcional. Requer chave própria de provedor; chamadas podem gerar custos. A automação local exige configuração adicional no Termux, e testes Linux não comprovam funcionamento em telefone.
- **Material You Starter Kit:** starter independente com tokens CSS, demos web e exemplos Android em Kotlin/Jetpack Compose. Não é afiliado nem endossado pela Google; veja no repositório os limites do catálogo e das integrações.
- **Atlas, Fluxo e Órbita:** demonstrações web com dados fictícios. Sem backend, autenticação ou pagamentos; alterações locais não persistem após recarregar.
- **Zyon Pet Store:** conceito independente, sem vínculo ou aprovação da empresa. Agendamento e painel são simulados; nenhum pedido real é enviado.
- **IconBro:** fork comunitário não oficial do Iconify, com suporte experimental ao Android 14. Compatibilidade depende do Android, ROM, root e framework Xposed; consulte créditos e limitações no repositório.

## Funcionalidades
- Alternância de tema claro/escuro.
- Filtros de projetos com indicação acessível da contagem.
- Painel demonstrativo que troca período, números e gráfico usando apenas dados fictícios.
- Gerador de resumo de contato com cópia e alternativa manual. Não envia nem armazena dados.
- Layout adaptável, navegação por teclado, foco visível e respeito à preferência de movimento reduzido.
- Sem dependências externas, análise de tráfego ou cookies.

## Visualizar localmente
Abra `index.html` em um navegador moderno. Não é necessário instalar ferramentas nem configurar chaves para visualizar a página.

## Testes
`python test_portfolio.py` executa os testes de navegador com Python, Playwright e Chromium. O teste procura Chromium no sistema; para indicar um binário específico, defina `PORTFOLIO_CHROMIUM=/caminho/para/chromium`. Valida projetos e links essenciais, filtros, temas, painel, cópia/fallback, ausência de erros de JavaScript e rolagem horizontal em larguras de 320 a 1440 px. Gera capturas locais `desktop.png` e `mobile.png`.

## Personalizar e limites
Edite conteúdo e links em `index.html`, estilos em `style.css` e interações em `script.js`. O contato via WhatsApp não está configurado; nenhum telefone foi inventado ou exposto. O formulário de resumo não transmite nem salva informações. Dados reais, integrações, login e pagamentos não fazem parte das demonstrações deste portfólio.
