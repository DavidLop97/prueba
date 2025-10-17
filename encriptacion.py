"""
Sistema de Encriptación - Interfaz Simple con Streamlit
Todas las técnicas en una sola página
"""

import streamlit as st
from Crypto.Cipher import AES, ChaCha20
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Hash import SHA256
import base64

# Configuración de la página
st.set_page_config(page_title="Sistema de Encriptación", page_icon="🔐", layout="wide")

# Título
st.title("🔐 Sistema de Encriptación")
st.markdown("### 5 Técnicas de Encriptación en una Sola Página")
st.divider()

# ============================================================================
# 1. ENCRIPTACIÓN SIMÉTRICA (AES)
# ============================================================================
def encriptacion_simetrica():
    st.subheader("🔵 1. Encriptación Simétrica (AES)")
    
    mensaje = "Hola Mundo Secreto"
    clave = get_random_bytes(32)  # 256 bits
    
    # Encriptar
    cifrador = AES.new(clave, AES.MODE_CBC)
    cifrado = cifrador.encrypt(pad(mensaje.encode(), AES.block_size))
    
    # Desencriptar
    descifrador = AES.new(clave, AES.MODE_CBC, cifrador.iv)
    descifrado = unpad(descifrador.decrypt(cifrado), AES.block_size).decode()
    
    # Mostrar resultados
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Mensaje Original:**")
        st.info(mensaje)
        st.write("**Texto Cifrado:**")
        st.code(base64.b64encode(cifrado).decode()[:50] + "...")
    with col2:
        st.write("**Texto Descifrado:**")
        st.success(descifrado)
        st.write("**¿Funciona?**")
        if mensaje == descifrado:
            st.success("✅ CORRECTO")
        else:
            st.error("❌ ERROR")
    
    st.caption("💡 AES usa la misma clave para encriptar y desencriptar (rápido y seguro)")
    st.divider()

# ============================================================================
# 2. ENCRIPTACIÓN ASIMÉTRICA (RSA)
# ============================================================================
def encriptacion_asimetrica():
    st.subheader("🟢 2. Encriptación Asimétrica (RSA)")
    
    mensaje = "Mensaje con RSA"
    
    # Generar claves
    clave_privada = RSA.generate(2048)
    clave_publica = clave_privada.publickey()
    
    # Encriptar con pública
    cifrador = PKCS1_OAEP.new(clave_publica)
    cifrado = cifrador.encrypt(mensaje.encode())
    
    # Desencriptar con privada
    descifrador = PKCS1_OAEP.new(clave_privada)
    descifrado = descifrador.decrypt(cifrado).decode()
    
    # Mostrar resultados
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Mensaje Original:**")
        st.info(mensaje)
        st.write("**Texto Cifrado:**")
        st.code(base64.b64encode(cifrado).decode()[:50] + "...")
    with col2:
        st.write("**Texto Descifrado:**")
        st.success(descifrado)
        st.write("**¿Funciona?**")
        if mensaje == descifrado:
            st.success("✅ CORRECTO")
        else:
            st.error("❌ ERROR")
    
    st.caption("💡 RSA usa dos claves: pública (cifrar) y privada (descifrar)")
    st.divider()

# ============================================================================
# 3. HASHING (SHA-256)
# ============================================================================
def hashing():
    st.subheader("🟣 3. Hashing (SHA-256)")
    
    mensaje = "MiContraseña123"
    
    # Generar hash
    hash_obj = SHA256.new(mensaje.encode())
    hash_resultado = hash_obj.hexdigest()
    
    # Hash de mensaje modificado
    mensaje_mod = "MiContraseña124"
    hash_mod = SHA256.new(mensaje_mod.encode()).hexdigest()
    
    # Mostrar resultados
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Mensaje:**")
        st.info(mensaje)
        st.write("**Hash SHA-256:**")
        st.code(hash_resultado)
    with col2:
        st.write("**Mensaje Modificado:**")
        st.warning(mensaje_mod)
        st.write("**Hash Modificado:**")
        st.code(hash_mod)
    
    if hash_resultado != hash_mod:
        st.success("✅ Los hashes son DIFERENTES (correcto)")
    else:
        st.error("❌ ERROR: Los hashes son iguales")
    
    st.caption("💡 Hash es unidireccional: no se puede revertir, usado para verificar integridad")
    st.divider()

# ============================================================================
# 4. STREAM CIPHER (ChaCha20)
# ============================================================================
def stream_cipher():
    st.subheader("🟠 4. Criptografía de Flujo (ChaCha20)")
    
    mensaje = "Stream Cipher es muy rápido"
    clave = get_random_bytes(32)
    
    # Encriptar
    cifrador = ChaCha20.new(key=clave)
    cifrado = cifrador.encrypt(mensaje.encode())
    
    # Desencriptar
    descifrador = ChaCha20.new(key=clave, nonce=cifrador.nonce)
    descifrado = descifrador.decrypt(cifrado).decode()
    
    # Mostrar resultados
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Mensaje Original:**")
        st.info(mensaje)
        st.write("**Texto Cifrado:**")
        st.code(base64.b64encode(cifrado).decode())
    with col2:
        st.write("**Texto Descifrado:**")
        st.success(descifrado)
        st.write("**¿Funciona?**")
        if mensaje == descifrado:
            st.success("✅ CORRECTO")
        else:
            st.error("❌ ERROR")
    
    st.caption("💡 ChaCha20 cifra byte por byte, muy rápido para streaming")
    st.divider()

# ============================================================================
# 5. ENCRIPTACIÓN HÍBRIDA (RSA + AES)
# ============================================================================
def encriptacion_hibrida():
    st.subheader("🔴 5. Encriptación Híbrida (RSA + AES)")
    
    mensaje = "Mensaje largo con encriptación híbrida"
    
    # Generar claves
    clave_rsa = RSA.generate(2048)
    clave_aes = get_random_bytes(32)
    
    # Encriptar mensaje con AES
    cifrador_aes = AES.new(clave_aes, AES.MODE_CBC)
    mensaje_cifrado = cifrador_aes.encrypt(pad(mensaje.encode(), AES.block_size))
    
    # Encriptar clave AES con RSA
    cifrador_rsa = PKCS1_OAEP.new(clave_rsa.publickey())
    clave_cifrada = cifrador_rsa.encrypt(clave_aes)
    
    # Desencriptar clave AES con RSA
    descifrador_rsa = PKCS1_OAEP.new(clave_rsa)
    clave_recuperada = descifrador_rsa.decrypt(clave_cifrada)
    
    # Desencriptar mensaje con AES
    descifrador_aes = AES.new(clave_recuperada, AES.MODE_CBC, cifrador_aes.iv)
    descifrado = unpad(descifrador_aes.decrypt(mensaje_cifrado), AES.block_size).decode()
    
    # Mostrar resultados
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Mensaje Original:**")
        st.info(mensaje)
        st.write("**Clave AES cifrada con RSA:**")
        st.code(base64.b64encode(clave_cifrada).decode()[:50] + "...")
        st.write("**Mensaje cifrado con AES:**")
        st.code(base64.b64encode(mensaje_cifrado).decode()[:50] + "...")
    with col2:
        st.write("**Texto Descifrado:**")
        st.success(descifrado)
        st.write("**¿Funciona?**")
        if mensaje == descifrado:
            st.success("✅ CORRECTO")
        else:
            st.error("❌ ERROR")
    
    st.caption("💡 Híbrida combina RSA (para la clave) + AES (para el mensaje): seguro y rápido")
    st.divider()

# ============================================================================
# INTERFAZ PRINCIPAL
# ============================================================================

# Botones en columnas
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("🔵 AES", use_container_width=True):
        st.session_state.tecnica = 1

with col2:
    if st.button("🟢 RSA", use_container_width=True):
        st.session_state.tecnica = 2

with col3:
    if st.button("🟣 Hash", use_container_width=True):
        st.session_state.tecnica = 3

with col4:
    if st.button("🟠 Stream", use_container_width=True):
        st.session_state.tecnica = 4

with col5:
    if st.button("🔴 Híbrida", use_container_width=True):
        st.session_state.tecnica = 5

# Botón para ejecutar todas
if st.button("▶️ EJECUTAR TODAS LAS TÉCNICAS", type="primary", use_container_width=True):
    st.session_state.tecnica = 'todas'

st.divider()

# Ejecutar según selección
if 'tecnica' in st.session_state:
    if st.session_state.tecnica == 1:
        encriptacion_simetrica()
    elif st.session_state.tecnica == 2:
        encriptacion_asimetrica()
    elif st.session_state.tecnica == 3:
        hashing()
    elif st.session_state.tecnica == 4:
        stream_cipher()
    elif st.session_state.tecnica == 5:
        encriptacion_hibrida()
    elif st.session_state.tecnica == 'todas':
        encriptacion_simetrica()
        encriptacion_asimetrica()
        hashing()
        stream_cipher()
        encriptacion_hibrida()

# Resumen al final
if 'tecnica' in st.session_state:
    st.success("### 📊 Resumen de Técnicas:")
    st.markdown("""
    - **🔵 AES (Simétrica):** Misma clave para encriptar/desencriptar - Rápido
    - **🟢 RSA (Asimétrica):** Clave pública/privada - Seguro para compartir claves
    - **🟣 Hash (SHA-256):** Unidireccional - Verificar integridad de datos
    - **🟠 Stream (ChaCha20):** Cifrado por flujo - Muy rápido para datos grandes
    - **🔴 Híbrida (RSA+AES):** Combina lo mejor de ambos mundos
    """)