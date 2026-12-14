-- 0009. Lista para campanha de Natal · nota 82/100
-- SQL Day-to-Day · pedido de Rafael Nogueira, Gerente de Marketing
-- me tira a lista de e-mails dos clientes ativos? vou mandar a campanha de natal só pra eles
-- tem uma coluna "ativo" na tabela de clientes, deve ser fácil 🙏
--
-- Resposta ao solicitante:
-- Oi, bom dia Rafael. Segue abaixo a lista de emails com clientes ativos.

SELECT DISTINCT ON (regexp_replace(c.cpf, '\D', '', 'g')) lower(trim(c.email)) AS email
FROM clientes c
WHERE c.ativo                                      -- opt-in (LGPD), não "cliente ativo"
  AND c.email !~* '^\s*(teste@|qa\+)'              -- sem contas de teste
  AND EXISTS (SELECT 1 FROM pedidos p
              WHERE p.cliente_id = c.id
                AND p.criado_em >= '2026-12-01'::date - 90
                AND lower(trim(p.status)) IN ('entregue', 'enviado', 'pago'))
ORDER BY regexp_replace(c.cpf, '\D', '', 'g'), c.criado_em DESC;
