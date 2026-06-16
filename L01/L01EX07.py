'''
7 - Qual é o seu Signo? Solicite o dia e o mês de nascimento do usuário. Com base
nesses valores, use condicionais para determinar o signo.
'''

dia = int(input ("Que dia você nasceu?"))
mes = (input ("Que mês você nasceu?"))

if 22 <= dia <= 31 and mes == "Dezembro":
    signo = "Capricórnio"
else:
  if 1 <= dia <= 19 and mes == "Janeiro":
    signo = "Capricórnio"
  else:
    if 20 <= dia <= 31 and mes == "Janeiro":
        signo = "Aquário"
    else:
       if 1 <= dia <= 18 and mes == "Fevereiro":
          signo = "Aquário"
       else:
          if 19 <= dia <= 29 and mes == "Fevereiro": 
             signo = "Peixes"
          else:
             if 1 <= dia <= 20 and mes == "Março":
                signo = "Peixes"
             else:
                if 21 <= dia <= 31 and mes == "Março":
                   signo = "Áries"
                else:
                   if 1 <= dia <= 19 and mes == "Abril":
                      signo = "Áries"
                   else: 
                      if 20 <= dia <= 30 and mes == "Abril":
                         signo = "Touro"
                      else:
                         if 1 <= dia <= 20 and mes == "Maio":
                            signo = "Touro"
                         else: 
                            if 21 <= dia <= 31 and mes == "Maio":
                               signo = "Gêmeos"
                            else: 
                               if 1 <= dia <= 20 and mes == "Junho":
                                  signo = "Gêmeos"
                               else:
                                  if 21 <= dia <= 30 and mes == "Junho":
                                     signo = "Câncer"
                                  else: 
                                     if 1 <= dia <= 22 and mes == "Julho":
                                        signo = "Câncer"
                                     else:
                                        if 23 <= dia <= 31 and mes == "Julho":
                                           signo = "Leão"
                                        else: 
                                           if 1 <= dia <= 22 and mes == "Agosto":
                                              signo = "Leão"
                                           else: 
                                              if 23 <= dia <= 31 and mes == "Agosto": 
                                                 signo = "Virgem"
                                              else:
                                                 if 1 <= dia <= 22 and mes == "Setembro":
                                                    signo = "Virgem"
                                                 else:
                                                    if 23 <= dia <= 30 and mes == "Setembro": 
                                                       signo = "Libra"
                                                    else:
                                                       if 1 <= dia <= 22 and mes == "Outubro":
                                                          signo = "Libra"
                                                       else:
                                                          if 23 <= dia <= 31 and mes == "Outubro":
                                                             signo = "Escorpião"
                                                          else:
                                                             if 1 <= dia <= 21 and mes == "Novembro":
                                                                signo = "Escorpião"
                                                             else:
                                                                if 22 <= dia <= 30 and mes == "Novembro":
                                                                   signo = "Sagitário"
                                                                else: 
                                                                   if 1 <= dia <= 21 and mes == "Dezembro":
                                                                      signo = "Sagitário"
print (f"O seu sgino é {signo}")