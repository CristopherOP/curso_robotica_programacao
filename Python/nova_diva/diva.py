import threading
import time
import pyttsx3
import pyaudio
import speech_recognition as spr
import serial 

arduino = False
porta = "COM10"
velocidade = 115200
onoff = False
mensagens_recebidas = 1

try : 
    ard = serial.max(porta, velocidade, timeout = 0.2)
except : print("Verifique a porta do arduino.")
def handle_data(data):
    global mensagens_recebidas
    print("Recebi"+ str(mensagens_recebidas)+ ":"+ data)
    mensagens_recebidas += 1 
def leitura_porta(ser):
    global arduino, onoff 
    while not arduino:
        arduino = True
        while True :
            leitura = ser.redline().decode()
            if leitura != "" :
                handle_data (leitura)
                if onoff : 
                    print("Desligar arduino")
                    break
ler_serial = threading.Thread(target=leitura_porta, args=(ard,))
ler_serial.start()
print("Preparando o arduino")
time.sleep(2)
print("Arduino pronto")
voz_texto = pyttsx3.init()
reconhecedor = spr.Recognizer
mic = spr.Microphone
with mic as fonte:
    reconhecedor.adjust_for_ambient_noise(fonte)
    print("Para me ativar chame, pelo meu nome")
    voz_texto.say("Para me ativar, chame pelo meu nome")
    voz_texto.runAndWait()
    voz_texto.stop()
    audio = reconhecedor.listen(fonte)
    print("Enviando para reconhecimento")
    try :
        texto = reconhecedor.recognize_google(audio, language="Pt,Br")
        print("Você disse::{}".format(texto))
        while (texto=="Diva"):
            reconhecedor.adjust_for_ambient_noise(fonte)
            voz_texto.say("O que?")
            voz_texto.runAndWait()
            voz_texto.stop()
            audio = reconhecedor.listen(fonte)
            print("Enviando para reconhecimento")
            try :
                texto2 = reconhecedor.recognize_google(audio, language="Pt,Br")
                voz_texto.say("Você disse::{}".format(texto))
                voz_texto.runAndWait()
                voz_texto.stop()
                print("Voce disse ::{}".format(texto))

                if (texto2 == "Acenda"):
                    print("Enviando")
                    ard.write('ligar led\n'.encode())
                    time.sleep(2)
                    
                elif (texto2 == "Apague"):
                    print("Enviando")
                    ard.write('desligar led\n'.encode())
                    time.sleep(2)

                elif (texto2 == "Conte uma piada"):
                    voz_texto.say("Você conhece a piada do pônei? pô, nem eu")
                    time.sleep(2)

                elif (texto2 == "Clima"):
                    print("Enviando")
                    ard.write('clima\n'.encode())
                    time.sleep(2)
                
                elif (texto2 == "Filme"):
                    voz_texto.say("As branquelas")
                    time.sleep(2)
                
                elif (texto2 == "Createjoy"):
                    voz_texto.say("A escola CreteJoy foi fundada em 2019 em Itaúna por sua co-fundadora Livia Moura")
                    time.sleep(2)
                
                elif (texto2 == "Cursos"):
                    voz_texto.say("A CreatJoy disponibiliza 7 cursos, dentre eles Star, Player, Adventure, Geek, Maker, Advanced e Startup")
                    time.sleep(2)
                
                elif (texto2 == "Moeda"):
                    voz_texto.say("Quando os alunos concluem as atividades e são ativos em sala de aula, recebem a nossa moeda chamada de Joy")
                    time.sleep(2)
                
                elif (texto2 == "Projetos"):
                    voz_texto.say("Desde sua fundação em 2019 a CreateJoy finalizou 284 projetos")
                    time.sleep(2)
                
                elif (texto2 == "Curiosidades"):
                    voz_texto.say("Sabia que as girafas podem dormir apenas 10 minutos por dia? por causa de seu longo pescoço, levantar-se imediatamente em situações perigosas é impossivel pelo tamanho de seu pescoço, e por isso passaram a ser os mamiferos que dormem por menos tempo.")
                    time.sleep(2)

                elif (texto2 == "Pare"):
                    voz_texto.stop()
                                        
                elif (texto2 == "Dispensado"):
                    texto = texto2
                    voz_texto.say("Ok, irei embora. Adeus")
                    voz_texto.runAndWait()
                    voz_texto.stop()
                    print("Ok, irei embora. Adeus")
                
            except:
                voz_texto.say("Não entendi o que você disse.")
                voz_texto.runAndWait()
                voz_texto.stop()
                print("Não entendi o que você disse.")
                print(" ")
    except:
        voz_texto.say("Ok, então você não quer falar comigo. Adeus")
        voz_texto.runAndWait()
        voz_texto.stop()
        print("Ok, então você não quer falar comigo. Adeus")