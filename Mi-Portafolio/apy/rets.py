import requests
import json

# URL base de la API
BASE_URL = 'http://localhost:5000'

def test_api():
    print('🧪 PROBANDO API REST\n')
    
    # 1. Probar endpoint principal
    print('1️⃣ Probando endpoint principal...')
    response = requests.get(f'{BASE_URL}/')
    print(f'   Status: {response.status_code}')
    print(f'   Respuesta: {response.json()}\n')
    
    # 2. Crear un proyecto
    print('2️⃣ Creando un proyecto...')
    project_data = {
        'title': 'Sistema de Gestión',
        'description': 'App web con Python y Django',
        'technologies': ['Python', 'Django', 'MySQL'],
        'github': 'https://github.com/usuario/proyecto',
        'demo': 'https://demo.com'
    }
    response = requests.post(f'{BASE_URL}/api/proyectos', json=project_data)
    print(f'   Status: {response.status_code}')
    print(f'   Respuesta: {json.dumps(response.json(), indent=2)}\n')
    
    # 3. Obtener todos los proyectos
    print('3️⃣ Obteniendo todos los proyectos...')
    response = requests.get(f'{BASE_URL}/api/proyectos')
    print(f'   Status: {response.status_code}')
    print(f'   Total proyectos: {response.json()["total"]}\n')
    
    # 4. Crear una habilidad
    print('4️⃣ Creando una habilidad...')
    skill_data = {
        'name': 'Python',
        'level': 85,
        'category': 'Backend'
    }
    response = requests.post(f'{BASE_URL}/api/habilidades', json=skill_data)
    print(f'   Status: {response.status_code}')
    print(f'   Respuesta: {json.dumps(response.json(), indent=2)}\n')
    
    # 5. Enviar mensaje de contacto
    print('5️⃣ Enviando mensaje de contacto...')
    contact_data = {
        'name': 'Juan Pérez',
        'email': 'juan@example.com',
        'message': '¡Hola! Me interesa tu trabajo.'
    }
    response = requests.post(f'{BASE_URL}/api/contacto', json=contact_data)
    print(f'   Status: {response.status_code}')
    print(f'   Respuesta: {json.dumps(response.json(), indent=2)}\n')
    
    # 6. Obtener estadísticas
    print('6️⃣ Obteniendo estadísticas...')
    response = requests.get(f'{BASE_URL}/api/stats')
    print(f'   Status: {response.status_code}')
    print(f'   Respuesta: {json.dumps(response.json(), indent=2)}\n')
    
    print('✅ ¡Todas las pruebas completadas!')

if __name__ == '__main__':
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print('❌ Error: No se pudo conectar a la API')
        print('   Asegúrate de que la API esté corriendo en http://localhost:5000')