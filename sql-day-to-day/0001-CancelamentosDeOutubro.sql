-- 0001. Cancelamentos de outubro · nota 85/100
-- SQL Day-to-Day · pedido de Juliana Prado, Coordenadora de Atendimento
-- oi! tudo bem? 😊
-- consegue me passar quantos pedidos foram cancelados em outubro? vou levar pra reunião de quinta com a diretoria
-- valeu!!
--
-- Resposta ao solicitante:
-- Olá juliana. Segue abaixo o quantidade dos pedidos CRIADOS em outubro que foram cancelados. A quantidade foi 840

SELECT COUNT(id)
FROM pedidos
WHERE status IN ('cancelado', 'canc.', 'Cancelled', 'CANCELADO')
  AND criado_em >= '2026-10-01'
  AND criado_em <  '2026-11-01';
