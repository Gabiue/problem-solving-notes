-- 0006. Mais vendidos de 2025 · nota 100/100
-- SQL Day-to-Day · pedido de Bruno Teixeira, Gerente Comercial
-- Oi,
--
-- Me passa os 10 produtos que mais venderam em 2025? Vou usar para negociar condições comerciais com os vendedores para 2026.
--
-- Abs,
-- Bruno
--
-- Resposta ao solicitante:
-- Olá, Bruno. Segue o top 10 de produtos mais vendidos em 2025, por quantidade, com a receita ao lado. O primeiro é o Moletom Orion 692, com 3.979 unidades (R$ 506.180,14).
--
-- Premissas: considerei só vendas efetivadas (entregue, enviado ou pago); cancelados e devolvidos ficaram de fora. A receita usa o preço pago pelo cliente, não o preço de tabela atual.
--
-- Atenção: o status do pedido tem grafias diferentes para o mesmo valor (ex.: "cancelado", "CANCELADO", "canc."), o que pode afetar outros relatórios. Sugiro padronizar na origem.

SELECT pr.id,
       pr.nome,
       sum(ip.quantidade)                           AS unidades,
       round(sum(ip.quantidade * ip.preco_unitario), 2) AS receita
FROM itens_pedido ip
JOIN pedidos  pe ON pe.id = ip.pedido_id
JOIN produtos pr ON pr.id = ip.produto_id
WHERE pe.criado_em >= '2025-01-01'
  AND pe.criado_em <  '2026-01-01'
  AND lower(trim(pe.status)) IN ('entregue', 'enviado', 'pago')
GROUP BY pr.id, pr.nome
ORDER BY unidades DESC
LIMIT 10;
