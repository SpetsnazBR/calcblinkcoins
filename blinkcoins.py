def main():
    _ref_blink = 3000
    _ref_real = 120.00
    taxa = _ref_real / _ref_blink
    print("=== Conversor de Moedas: Blinkcoin para Real ===")
    print(f"Taxa de conversão atual: 1 Blinkcoin = R$ {taxa:.2f}")
    print("------------------------------------------------")

    while True:
        try:
            entrada = input("Digite o valor em Blinkcoins (ou 's' para sair): ").strip()
            
            if entrada.lower() in ['s', 'sair', 'exit']:
                print("Encerrando o conversor.")
                break
            
            qtd_blink = float(entrada)
            valor_em_reais = qtd_blink * taxa
            
            print(f"💰 {qtd_blink:g} Blinkcoins correspondem a: R$ {valor_em_reais:.2f}\n")
            
        except ValueError:
            print("Erro: Por favor, digite apenas números.\n")

if __name__ == "__main__":
    main()