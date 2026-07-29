
Segue o módulo com os layouts de picking do fluxo de inventário, cobrindo os  documentos definidos:

Como pedido, ficou reduzido ao mínimo de actions possível: só 2 (uma para a LP, outra que cobre as  Guias em simultâneo). O template decide sozinho se mostra "V/" e "Fornecedor:" (receção) ou o layout normal com "Endereço Entrega:", com base no nome do Tipo de Operação do picking.

⚠️ Ponto de atenção antes de por em produção: para  funcionar, os Tipos de Operação em Inventário > Configuração têm de estar nomeados exatamente "V/ Guia de Entrega", "V/ Guia de Devolução" e "V/ Guia de Remessa" (com a barra). Se o nome não bater certo, o documento sai como Guia normal em vez de V/ Guia — não dá erro, só sai o layout errado.

Também como pedido, cada documento sai automaticamente em Português ou Inglês consoante a moeda da empresa emissora (AOA = PT-PT, qualquer outra = EN-GB) — não é preciso escolher nada manualmente.



Cumprimentos,
Amilton