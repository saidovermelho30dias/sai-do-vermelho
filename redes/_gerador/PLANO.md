# Plano das redes – Sai do Vermelho em 30 Dias

Arquivo de trabalho da rotina semanal. Atualize ao fim de cada execução.

## Regras fixas
- Perfil: Instagram @saidovermelho30dias (conta 17841442568875100). TikTok conectado só para leitura: publicar lá exige reconectar com permissão de publicação (https://onboard.windsor.ai/app/tiktok_organic_v2). Enquanto isso, só Instagram.
- Produto: kit "Sai do Vermelho em 30 Dias" (guia + planilha + desafio de 30 dias + 6 modelos de mensagem), R$ 37, link na bio. Não anunciar desconto: o preço na Kiwify só muda com o dono.
- Nunca citar o nome do dono, nunca prometer quitar ou limpar nome, nunca dar conselho jurídico ou de investimento individual. Fatos sobre leis, prazos e valores: conferir na web antes.
- Sem posts em 24/12, 25/12, 31/12 e 01/01.
- Tom: acolhedor, direto, sem julgamento e sem economês. Português do Brasil.

## Formato e horários (horário de Brasília)
- Reel 20 s, 1080x1920: gancho visível no quadro 0 (pergunta ou número), 3 cenas com uma ideia cada, cena final clara com chamada. Publicar às 12h (15:00 UTC) com share_to_feed: true.
- Carrossel 5 imagens, 1080x1350: capa com gancho, 3 passos, fechamento com "salve". Publicar às 19h (22:00 UTC).
- Mix semanal (desde 16/12/2026): 3 Reels + 2 carrosséis. Motivo: carrosséis só alcançam seguidores (2 a 3 contas); Reels são o único formato que chega a quem não segue (4 a 7 contas). Reels de teste (trial) de 12 e 13/12 tiveram alcance 0, então não usar trial.
- No máximo 1 post de venda direta por semana (cena final com "Link na bio").

## Como gerar as mídias
- Carrosséis: `python3 redes/_gerador/slides.py <spec.json> redes/loteN` (formato em lote3_slides.json; nomes postN_slideK.jpg, N segue a numeração).
- Reels: `python3 redes/_gerador/reel.py <spec.json> <nome> redes/lote2/reel4_ligar_negociar.mp4 redes/loteN/<nome>.mp4` (a trilha instrumental vem do reel4).
- Conferir imagens e quadros antes do commit. Commit em main e push: o GitHub Pages publica em https://saidovermelho30dias.github.io/sai-do-vermelho/redes/loteN/...

## Temas já publicados (não repetir)
Você sabe quanto deve; pagamento mínimo; 3 vilões; data da liberdade; Registrato; avalanche x bola de neve; juros por mês; orçamento em 3 colunas; o que falar ao negociar; golpe da falsa negociação; 13º salário; Lei do Superendividamento; festas sem dívida nova; reserva de R$ 20; planejar IPVA/IPTU/material escolar; metas de 2027 com número; nome negativado: quanto tempo fica (5 anos CDC art. 43, 5 dias úteis Súmula 548); juros do cheque especial (teto 8% a.m., Res. CMN 4.765/2019); lista de dívidas em 15 minutos; comece 2027 com um plano (venda).

## Ideias para os próximos lotes
Serasa e Desenrola: o que é verdade; cartão de loja e crediário; empréstimo consignado e cuidado; renda extra simples; o que fazer quando a negociação falha; reserva de emergência por etapas; por dentro da planilha (venda); depoimento de método (sem inventar pessoas).

## Agendamento
- Cada post é uma tarefa agendada única (create_trigger com run_once_at), criada pela rotina semanal "Redes – produzir e agendar o próximo lote". Sempre confira com list_triggers que as tarefas existem antes de dar o lote por agendado.
- ATENÇÃO (23/12/2026): numa execução agendada, create_trigger foi recusado ("precisa da aprovação do usuário, pedida só num turno que responde a uma mensagem dele"). A rotina produz e faz push, mas só consegue agendar quando o dono responde na sessão da rotina (ex.: "agende o lote 4"). Os textos prontos de cada tarefa ficam em redes/_gerador/loteN_agendamento.md.
- O dono pediu em 19/12/2026 que os posts continuem sem interrupção: a rotina produz e agenda sem esperar aprovação.

## Histórico
| Lote | Datas | Posts | Observação |
| --- | --- | --- | --- |
| 1 | 27/11 a 03/12 | 3 carrosséis + 2 Reels | publicado |
| 2 | 07/12 a 11/12 | 3 carrosséis + 2 Reels | publicado; alcance 2 a 7 contas por post, 3 seguidores |
| 3 | 19/12 a 23/12 | 2 carrosséis + 3 Reels | produzido em 16/12, mas as publicações não foram agendadas (nada saiu de 12 a 19/12). Reagendado em 19/12 como tarefas únicas: 20/12 Reel festas, 21/12 Reel 13º (gancho sem data), 22/12 carrossel janeiro, 23/12 Reel reserva R$ 20; carrossel superendividamento publicado já em 19/12 (id 18004865337032141), a pedido do dono |
| 3 (alcance) | 19/12 a 23/12 | — | alcance lido em 23/12: 2 a 3 contas por post, 0 salvamentos e 0 compartilhamentos; todas as 5 publicações saíram sem erro |
| 4 | 26/12 a 30/12 | 2 carrosséis + 3 Reels | produzido e publicado no Pages em 23/12 (commit 4d4d107); AGENDAMENTO RECUSADO pela plataforma (falta aprovação do dono). 26/12 Reel metas 2027; 27/12 carrossel nome negativado; 28/12 Reel cheque especial; 29/12 carrossel lista de dívidas; 30/12 Reel venda "Comece 2027" |
