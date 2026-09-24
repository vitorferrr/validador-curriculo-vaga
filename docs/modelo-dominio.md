# Modelo de Domínio — Validador de Compatibilidade Currículo × Vaga

| Termo | Classificação | Por quê |
| --- | --- | --- |
| Curriculo | Entidade | Tem identidade própria (um id) que persiste mesmo que o conteúdo mude — se o candidato reenviar uma versão corrigida, ainda é "o mesmo" currículo, não um novo. |
| Vaga | Entidade | Mesma lógica: tem id próprio e pode ter seus requisitos editados ao longo do tempo sem deixar de ser "a mesma" vaga. |
| RequisitosDaVaga | Value Object | Não tem identidade própria — é definido inteiramente pelo conjunto de requisitos que carrega. Duas listas de requisitos iguais são intercambiáveis; não faz sentido perguntar "qual instância" é. |
| IndiceAderencia | Value Object | Um número (0–100) definido só pelo próprio valor, imutável. Dois índices com o mesmo valor são o mesmo dado — não há nada além do número que os diferencie. |
| ParecerDeTriagem | Entidade | Tem identidade (id) e um ciclo de vida: nasce "pendente" e transiciona pra "homologado"/"rejeitado". É esse rastreamento de estado ao longo do tempo que exige identidade. |
| Homologacao | Evento/registro | Representa um fato que aconteceu em um instante (quem decidiu, quando, o quê) — não é editado depois, só é adicionado à trilha de auditoria. Funciona como um Domain Event, não como Entidade ou Value Object. |
| Recrutador | Entidade (fora do core) | Tem identidade própria (é uma pessoa/usuário do sistema), mas no mini projeto ele só é referenciado (quem homologou) — seus atributos e comportamentos não fazem parte do domínio que você está modelando aqui. |