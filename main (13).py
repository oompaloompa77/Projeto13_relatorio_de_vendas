# PROJETO 13 — Relatório de Vendas
# Autor: Professor Ricardo Rodrigues Lima
# Linguagem: Python 3

def linha():
    print("-" * 60)

def main():
    print("=" * 60)
    print("🛒 SISTEMA DE RELATÓRIO DE VENDAS")
    print("=" * 60)

    vendas = []

    while True:
        produto = input("\nDigite o nome do produto (ou 'sair' para encerrar): ").strip()
        if produto.lower() == "sair":
            break

        try:
            quantidade = int(input(f"Quantidade vendida de {produto}: "))
            preco = float(input(f"Preço unitário de {produto} (R$): "))
        except ValueError:
            print("⚠️ Entrada inválida! Tente novamente com números válidos.")
            continue

        total = quantidade * preco
        vendas.append({
            "Produto": produto,
            "Quantidade": quantidade,
            "Preço": preco,
            "Total": total
        })

        print(f"✅ Venda registrada: {quantidade}x {produto} → R${total:.2f}")

    linha()
    print("📋 RELATÓRIO FINAL DE VENDAS")
    linha()

    if not vendas:
        print("Nenhuma venda registrada.")
    else:
        # Total vendido
        total_geral = sum(v["Total"] for v in vendas)

        # Produto mais vendido (por quantidade)
        mais_vendido = max(vendas, key=lambda x: x["Quantidade"])

        # Média de faturamento por venda
        media_faturamento = total_geral / len(vendas)

        print(f"{'PRODUTO':<20}{'QTD':<10}{'PREÇO':<10}{'TOTAL (R$)':<15}")
        linha()
        for v in vendas:
            print(f"{v['Produto']:<20}{v['Quantidade']:<10}{v['Preço']:<10.2f}{v['Total']:<15.2f}")
        linha()

        print(f"💰 Total Geral de Vendas: R${total_geral:.2f}")
        print(f"🏆 Produto Mais Vendido: {mais_vendido['Produto']} ({mais_vendido['Quantidade']} unidades)")
        print(f"📊 Média de Faturamento por Venda: R${media_faturamento:.2f}")

    linha()
    print("✅ Fim do relatório. Até a próxima!")

if __name__ == "__main__":
    main()