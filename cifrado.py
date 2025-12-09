import collections

# El mensaje cifrado original
mensaje_cifrado = """
RIJ AZKKZHC PIKCE XT ACKCUXJHX SZX, E NZ PEJXKE, PXGIK XFDKXNEQE RIPI RIPQEHCK ET OENRCNPI AXNAX ZJ RKCHXKCI AX CJAXDXJAXJRCE
AX RTENX, E ACOXKXJRCE AXT RITEQIKERCIJCNPI OKXJHXDIDZTCNHE AX TE ACKXRRCIJ EJEKSZCNHE.
AZKKZHC OZX ZJ OERHIK AX DKCPXK IKAXJ XJ XT DEDXT AX TE RTENX IQKXKE XJ REHETZJVE XJ GZTCI AX 1936. DXKI AZKKZHC, RIPI IRZKKX RIJ
TEN DXKNIJETCAEAXN XJ TE MCNHIKCE, JI REVI AXT RCXTI. DXKNIJCOCREQE TE HKEACRCIJ KXvITZRCIJEKCE AX TE RTENX IQKXKE. NZ XJIKPX
DIDZTEKCAEA XJHKX TE RTENX HKEQEGEAIKE, KXOTXGEAE XJ XT XJHCXKKI PZTHCHZACJEKCI XJ QEKRXTIJE XT 22 AX JIvCXPQKX AX 1936,
PZXNHKE XNE CAXJHCOCRERCIJ. NZ PZXKHX OZX NCJ AZAE ZJ UITDX IQGXHCvI ET DKIRXNI KXvITZRCIJEKCI XJ PEKRME. NCJ AZKKZHC SZXAI PEN
TCQKX XT REPCJI DEKE SZX XT XNHETCJCNPI, RIJ TE RIPDTCRCAEA AXT UIQCXKJI AXT OKXJHX DIDZTEK V AX TE ACKXRRCIJ EJEKSZCNHE,
HXKPCJEKE XJ PEVI AX 1937 TE HEKXE AX TCSZCAEK TE KXvITZRCIJ, AXNPIKETCLEJAI E TE RTENX IQKXKE V OERCTCHEJAI RIJ XTTI XT DINHXKCIK
HKCZJOI OKEJSZCNHE.
"""

def analizar_frecuencias(texto):
    # Limpiamos el texto para contar solo letras
    letras = [char for char in texto if char.isalpha()]
    contador = collections.Counter(letras)
    total = len(letras)
    
    print("--- Análisis de Frecuencias (Top 10) ---")
    print(f"{'Letra':<5} {'Frecuencia':<10} {'%':<5}")
    for letra, cuenta in contador.most_common(10):
        porcentaje = (cuenta / total) * 100
        print(f"{letra:<5} {cuenta:<10} {porcentaje:.1f}%")
    print("-" * 30)

def descifrar(texto, clave):
    texto_plano = []
    for char in texto:
        # Mantenemos números, puntuación y espacios
        if not char.isalpha():
            texto_plano.append(char)
        else:
            # Buscamos la sustitución, si no existe dejamos la original (para depurar)
            decodificado = clave.get(char, char)
            texto_plano.append(decodificado)
    return "".join(texto_plano)

# DICCIONARIO DE SUSTITUCIÓN (Deducido mediante análisis)
# Pistas usadas: 
# X es muy frecuente -> E
# AZKKZHC repite mucho -> DURRUTI
# XT -> EL
key_mapping = {
    'A': 'D', 'B': 'Z', 'C': 'I', 'D': 'P', 'E': 'A', 
    'F': 'S', 'G': 'J', 'H': 'T', 'I': 'O', 'J': 'N', 
    'K': 'R', 'L': 'L', 'M': 'H', 'N': 'S', 'O': 'F', 
    'P': 'M', 'Q': 'B', 'R': 'C', 'S': 'Q', 'T': 'L', 
    'U': 'G', 'V': 'Y', 'W': 'W', 'X': 'E', 'Y': 'Y', 
    'Z': 'U',
    'v': 'V' # El texto contiene 'v' minúscula en "REVOLUCIONARIA"
}

# Ejecución
analizar_frecuencias(mensaje_cifrado)
mensaje_final = descifrar(mensaje_cifrado, key_mapping)

print("--- MENSAJE DESCIFRADO ---")
print(mensaje_final)
