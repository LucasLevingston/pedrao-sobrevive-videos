import json
def A(id,x,y,s=1.0,**k): return {"id":id,"x":x,"y":y,"escala":s,"sombra":False,**k}
def O(n,x,y,s=1.0,**k): return A("objeto:"+n,x,y,s,**k)
def P(pose,x=540,y=1560,s=.82,**k): return A("frente:"+pose,x,y,s,boia=k.pop("boia",12),**k)
barco=O("geladeira_barco",540,1590,boia=12)
onda=O("onda",540,2400,boia=16,fase=1.6)
def fins(*xs,y=1620,s=.86): return [O("barbatana",x,y,s,boia=10,fase=x,entra="pop") for x in xs]
def tubs(y=1770,s=.5,**k): return [O("tubarao",190,y,s,boia=14,espelhar=True,**k),O("tubarao",890,y,s,boia=14,fase=2,**k)]
cole=O("coleiras",540,1700,1.15,boia=10)
def T(txt,y=330,cor="amarelo",tam=86,**k): return {"texto":txt,"y":y,"cor":cor,"tam":tam,**k}
M="mar_noite"
def C(voz,fala,atores,cortes=None,**k):
    c={"voz":voz,"fala":fala,"fundo":k.pop("fundo",M),"atores":atores,"legenda_y":1690,**k}
    if cortes: c["cortes"]=cortes
    return c
cena=[]
cena.append(C("00","No outro episódio, o Pedrão estava quase sendo devorado.",
  [P("com_medo:desespero",treme=True),barco,*fins(140,940),onda],tags=[T("NO OUTRO EPISÓDIO")],tensao=True,
  cortes=[{"f":.5,"fundo":"fundo_mar","atores":[O("tubarao",540,1150,1.5,entra="esquerda",dur=.5,boia=20)],"camera":{"zoom":[1,1.2]}}]))
com=O("comentario",540,760,1.0,entra="pop")
cena.append(C("01","E o inscrito Lorenzo Fernandes acertou!",
  [P("apontando:surpresa",y=1640),barco|{"y":1670},onda|{"y":2480},com],tags=[T("ACERTOU!",y=260,cor="verde",t=.5)],transicao="zoom",min=4.0,sons=[[0.1,"ding"]],camera={"zoom":[1,1.04]},
  cortes=[{"f":.55,"camera":{"zoom":[1.08,1.12],"foco":[540,800]}}]))
cena.append(C("02","A geladeira afundando. Cinco tubarões em volta. E zero coxinhas.",
  [P("panico:desespero",vai=[540,1680,0,3]),barco|{"vai":[540,1710,0,3]},*fins(120,330,760,960,y=1640,s=.7),*fins(540,y=1700,s=.7),onda],tensao=True,
  tags=[T("5 TUBARÕES",cor="vermelho",cor_texto="branco")],
  cortes=[{"f":.36,"camera":{"zoom":[1.3,1.4],"foco":[540,1500]}},{"f":.68,"atores":[P("barriga:chorando",y=2330,s=1.9,boia=0)],"tags":[T("COXINHAS: 0",cor="branco")],"camera":{"zoom":[1.05,1.15]}}]))
cena.append(C("p1","Calma! Eu sou mecânico!",[P("chave:corajoso",pula=[0.2]),barco,*fins(140,940),onda],quem="pedrao",camera={"zoom":[1.2,1.3],"foco":[540,1150]},transicao="chicote"))
cena.append(C("03","Ele arrancou o fio da geladeira e fez duas coleiras.",
  [P("chave:bravo",treme=True),barco,*fins(140,940),onda],tags=[T("MODO MECÂNICO",cor="verde")],sons=[[0.6,"whoosh"]],
  cortes=[{"f":.5,"atores":[P("comemorando:feliz"),barco,onda,O("coleiras",540,1100,1.5,entra="pop")],"tags":[T("2 COLEIRAS")],"camera":{"zoom":[1.05,1.15],"foco":[540,1000]}}]))
cena.append(C("04","Prendeu um tubarão. Depois o outro. E saiu puxado pelo mar.",
  [P("apontando:corajoso"),barco,onda,O("tubarao",190,1770,.5,boia=14,espelhar=True,entra="esquerda"),O("coleiras",540,1700,1.15,boia=10,t=.6,entra="pop")],
  sons=[[0.5,"ding"],[1.5,"ding"],[2.4,"whoosh"]],
  cortes=[{"f":.36,"atores":[P("apontando:corajoso"),barco,onda,cole,*tubs()]},{"f":.68,"atores":[P("comemorando:feliz",treme=True),barco,onda,cole,*tubs()],"camera":{"zoom":[1,1.15],"tremer":[[0,1.2]]},"particulas":[{"tipo":"agua","x":540,"y":1650,"t":0,"n":60,"larg":400,"continuo":1.5,"dur":.8,"forca":.6}]}]))
cena.append(C("p2","Sai da frente, que eu tô sem freio!",[P("comemorando:feliz",treme=True),barco,onda,cole,*tubs()],quem="pedrao",camera={"zoom":[1.15,1.3],"foco":[540,1300],"tremer":[[0,3]]},tags=[T("SEM FREIO",cor="vermelho",cor_texto="branco")],cortes=[{"f":.55,"atores":[O("tubarao",250,1250,.9,boia=18,espelhar=True),O("tubarao",830,1500,.9,boia=18,fase=2)],"camera":{"zoom":[1,1.2],"tremer":[[0,2]]},"particulas":[{"tipo":"agua","x":540,"y":1650,"t":0,"n":60,"larg":500,"continuo":1.5,"dur":.8,"forca":.6}]}]))
navio=O("navio",330,900,2.4,boia=8)
cena.append(C("05","E olha o resgate! O navio jogou uma corda.",
  [O("navio",170,1100,.9,entra="esquerda",dur=1.0),P("acenando:feliz",pula=[0.6]),barco,onda,cole,*tubs()],tags=[T("RESGATE!",cor="verde")],transicao="onda",sons=[[0.3,"ding"]],
  cortes=[{"f":.52,"atores":[navio,O("corda",580,1330,1.0,entra="cima"),P("apontando:surpresa"),barco,onda,cole,*tubs()],"tags":[]}]))
cena.append(C("06","Era só segurar com as duas mãos.",
  [navio,O("corda",580,1330,1.0),P("comemorando:corajoso"),barco,onda,cole,*tubs()],tags=[T("2 MÃOS NA CORDA")],camera={"zoom":[1.1,1.22],"foco":[560,1100]}))
coz=O("cozinheiro",720,840,.6,entra="pop",boia=6)
borda=O("amurada",600,1110,.8,boia=4)
cena.append(C("07","Mas o cozinheiro do navio apareceu com uma bandeja de coxinha.",
  [O("cozinheiro",440,1400,1.0,entra="baixo",boia=6),O("amurada",540,1750,1.0)],tensao=True,sons=[[0.2,"ding"]],transicao="chicote",camera={"zoom":[1,1.12],"foco":[540,800]},
  cortes=[{"f":.55,"atores":[P("barriga:fome",y=2330,s=1.9,boia=0),O("coxinha",850,900,2.2,entra="pop",boia=14)],"tags":[T("COXINHA!")],"camera":{"zoom":[1.05,1.2]}}]))
cena.append(C("p3","Joga uma que eu pego!",[coz,borda,O("corda",580,1380),P("acenando:fome",pula=[0.3]),barco,onda,cole,*tubs()],quem="pedrao",camera={"zoom":[1.05,1.12]}))
jogada=O("coxinha",590,640,1.1,arco=[360,1220,0.2,1.0,260],gira=300)
cena.append(C("08","Agora ele tinha uma corda, dois tubarões e uma coxinha. Pra duas mãos.",
  [coz,borda,O("corda",620,1380),P("apontando:surpresa"),barco,onda,cole,*tubs(),jogada],
  cortes=[{"f":.36,"atores":[O("corda",700,1400,1.4),O("coleiras",330,1300,1.2,boia=10),P("comemorando:surpresa",y=1900,s=1.3,boia=0),O("coxinha",860,800,1.8,boia=14)],"tags":[T("1 CORDA + 2 TUBARÕES",tam=70),T("+ 1 COXINHA",y=450,tam=70,cor="branco")]},
          {"f":.7,"atores":[P("dando_ombros:desespero",y=2200,s=1.7,boia=0)],"tags":[T("MÃOS: 2",cor="vermelho",cor_texto="branco")],"camera":{"zoom":[1.05,1.15]}}]))
cena.append(C("09","E ele não ia soltar a coxinha.",[P("comendo:feliz",y=2300,s=1.9,boia=0)],tags=[T("NUNCA.",cor="verde")],camera={"zoom":[1,1.18]},sons=[[1.0,"crunch"]],transicao="coxinha"))
cena.append(C("10","Os tubarões sentiram o cheiro e puxaram pro outro lado.",
  [O("tubarao",540,1100,1.5,boia=20,entra="direita",dur=.6)],fundo="fundo_mar",tensao=True,transicao="onda",camera={"zoom":[1,1.2]},
  cortes=[{"f":.5,"fundo":M,"atores":[navio,O("corda",620,1330),P("panico:desespero",treme=True,vai=[470,1600,0,1.5]),barco|{"vai":[470,1630,0,1.5]},onda,cole,*tubs(vai=[540,1770,9,1])],"camera":{"zoom":[1,1.12],"tremer":[[0,1.5]]}}]))
cena.append(C("11","A corda começou a arrebentar. E os tubarões abriram a boca.",
  [navio,O("corda_rompendo",580,1330),P("com_medo:desespero",treme=True),barco,onda,cole,*tubs()],tensao=True,sons=[[1.0,"fail"]],camera={"zoom":[1.15,1.35],"foco":[570,950],"tremer":[[0,1.5]]},
  cortes=[{"f":.52,"fundo":"fundo_mar","atores":[O("tubarao",300,900,1.0,espelhar=True,boia=20,entra="esquerda",dur=.4),O("tubarao",780,1300,1.0,boia=20,fase=2,entra="direita",dur=.4)],"camera":{"zoom":[1,1.18]}}]))
cena.append({"voz":"12","tipo":"encerramento","tensao":True,"fundo":M,"fala":"Comenta o que você acha, pedrão sobrevive?","atores":[O("navio",170,1100,.8),P("com_medo:desespero",y=1730,vai=[540,1850,0,4.5]),O("geladeira_barco",540,1760,boia=12,vai=[540,1880,0,4.5]),*fins(130,950,y=1590),O("onda",540,2500,boia=16,fase=1.6)]})
d={"cenas":cena,"capa":{"fundo":M,"ator":"frente:panico:desespero","texto":["PEDRÃO","SOBREVIVE?"]},
"post":{"titulo":"Pedrão na ilha, parte 2: Sobrevive? #shorts","descricao":"Um inscrito acertou: o Pedrão prendeu dois tubarões e o resgate chegou. Só que o resgate trouxe coxinha.","hashtags":["#pedraosobrevive","#shorts","#animacao","#humor"]}}
json.dump(d,open("videos/ilha-geladeira-parte-2/roteiro.json","w"),ensure_ascii=False,indent=1)
