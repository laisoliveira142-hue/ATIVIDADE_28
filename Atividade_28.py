# Um sistema de monitoramento deve ler a temperatura de um servidor e classificar assim: até 60°C → “Normal”; entre 61°C e 80°C → “Atenção”; acima de 80°C → “Crítico — risco de superaquecimento!”.
temperatura = float(input("Insira a temperatura do servidor:"))
if temperatura <= 60:
    print("Normal")
elif 61 <= temperatura <= 80:
    print("Atenção")
elif temperatura > 80:
    print ("Critico - risco de superaquecimento")