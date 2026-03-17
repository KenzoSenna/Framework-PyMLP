def fazedora_de_tabela(linhas, colunas):
    contador = 0
    print("<table>")
    for i in range(linhas):
        print(f"\n<tr>linha: {i}")
        for _ in range(colunas):
            print(f"\n<td>{contador+1}</td>")
            contador += 1
        print("\n</tr>")
    print("</table>")
fazedora_de_tabela(100, 100)

# só fazer uma matrizona braba pocas ideias