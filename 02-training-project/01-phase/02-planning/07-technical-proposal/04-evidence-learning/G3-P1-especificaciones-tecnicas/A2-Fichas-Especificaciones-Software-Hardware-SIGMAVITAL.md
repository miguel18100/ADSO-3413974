# A2 - Fichas de Especificaciones de Software y Hardware

**Proyecto:** SIGMAVITAL
**Producto:** G3-P1 - Especificaciones técnicas
**Versión:** 1.1
**Fecha:** 2 de diciembre de 2026
**Estado:** Especificaciones preliminares; sujetas a pruebas, cotizaciones y confirmación de variante.

## 1. Método y formato común

Se utiliza el mismo formato de ficha para los cuatro componentes. La estructura contiene identificación, descripción, característica con valor, unidad y método de verificación, cantidad, unidad de cantidad, normas o estándares, garantía/soporte, compatibilidad y observaciones.

Los valores de CPU, memoria, almacenamiento, concurrencia, tiempos y disponibilidad son objetivos de diseño para el escenario B adoptado como supuesto del equipo. No representan capacidad instalada ni pruebas ejecutadas. La selección de proveedor no se convierte en requisito de marca: se comparan configuraciones equivalentes en B1.

## 2. Ficha 1 - Software propio SIGMAVITAL

### 2.1 Identificación

| Campo | Valor |
|---|---|
| Identificador | SW-01 |
| Nombre | SIGMAVITAL |
| Tipo | Aplicación web de gestión operativa y administrativa |
| Descripción | Sistema para registrar y gestionar servicios, ambulancias, personal, pacientes, proveedores, documentos, PQRS y auditoría |
| Arquitectura | Monolito modular organizado en cuatro capas |
| Cantidad | 1 |
| Unidad de cantidad | Sistema lógico / proyecto |
| Ambiente | Desarrollo, pruebas y despliegue propuesto |
| Versión funcional | Según control de versiones del repositorio; no se declara versión productiva |
| Estándares | ISO/IEC 25010:2023 como modelo de calidad; HTTPS para transporte |
| Garantía / soporte | 90 días calendario propuestos en B7, pendientes de aprobación |
| Compatibilidad | Navegadores modernos; API REST HTTPS; base de datos MySQL 8/InnoDB |
| Observaciones | Especificación derivada de G1 y G2; implementación integral no verificada |

### 2.2 Características técnicas medibles

| N.º | Característica | Valor | Unidad | Método de verificación |
|---:|---|---:|---|---|
| 1 | Usuarios registrados de referencia | 120 | usuarios | Confirmación de escenario |
| 2 | Concurrencia máxima de diseño | 30 | sesiones simultáneas | Prueba de carga |
| 3 | Sedes de referencia | 2 | sedes | Validación de alcance |
| 4 | Arquitectura lógica | 4 | capas | Inspección de arquitectura y código |
| 5 | Tiempo de respuesta de operaciones comunes | ≤ 3 | segundos, p95 | Prueba de rendimiento |
| 6 | Tiempo de respuesta de operaciones complejas | ≤ 5 | segundos, p95 | Prueba de rendimiento |
| 7 | Disponibilidad objetivo | 99,5 | % mensual | Monitoreo mensual |
| 8 | RPO objetivo | ≤ 24 | horas | Ejercicio de recuperación |
| 9 | RTO objetivo | ≤ 4 | horas | Prueba de restauración cronometrada |
| 10 | Protocolo de acceso | HTTPS | TCP/443 | Inspección de configuración TLS |
| 11 | Base de datos | MySQL 8.0 / InnoDB | motor/versión | Verificación de versión y pruebas SQL |
| 12 | Control de acceso | RBAC | modelo | Pruebas de autorización por rol |

### 2.3 Licenciamiento y compatibilidad

El software se propone como desarrollo propio. La recomendación de licencia se documenta en A4 como modelo propietario / todos los derechos reservados, sujeto a ratificación expresa de los autores y a la revisión de titularidad. No se debe publicar un archivo LICENSE ni conceder permisos de redistribución hasta contar con esa decisión escrita.

## 3. Ficha 2 - Software y servicio de infraestructura: Docker, Compose y Nginx

### 3.1 Identificación

| Campo | Valor |
|---|---|
| Identificador | SW-02 |
| Nombre | Docker Engine, Docker Compose y Nginx |
| Tipo | Herramientas de contenedorización, ejecución y proxy inverso |
| Descripción | Ejecutar los servicios de la aplicación en contenedores y publicar el acceso web mediante proxy |
| Cantidad | 1 |
| Unidad de cantidad | Entorno de despliegue |
| Ambiente | Desarrollo, pruebas y despliegue propuesto |
| Estándares | HTTPS/TLS; protocolos de red definidos en G2 |
| Garantía / soporte | Según producto, edición y modalidad; por verificar |
| Compatibilidad | Linux Server; imágenes compatibles con PHP/Laravel y frontend web |
| Observaciones | Revisar por separado licencias, ediciones y condiciones de uso de cada producto |

### 3.2 Características técnicas medibles

| N.º | Característica | Valor | Unidad | Método de verificación |
|---:|---|---:|---|---|
| 1 | Entornos de configuración inicial | 1 | entorno | Inspección de compose.yaml |
| 2 | Servicios mínimos contenerizados | 3 | servicios (proxy, aplicación, workers) | `docker compose config` |
| 3 | Puerto público web | 443 | TCP | Escaneo y revisión de firewall |
| 4 | Redirección HTTP a HTTPS | 100 | % de solicitudes HTTP redirigidas | Prueba HTTP |
| 5 | Versión de TLS mínima propuesta | 1.2 | versión de protocolo | Escaneo de configuración TLS |
| 6 | Comprobación de salud | ≤ 30 | segundos entre verificaciones, objetivo | Inspección de healthcheck |
| 7 | Política de reinicio de servicios | `unless-stopped` o equivalente | política | Inspección de compose |
| 8 | Exposición de base de datos | 0 | puertos DB públicos | Revisión de reglas de red |
| 9 | Servicios web publicados | 1 | punto de entrada HTTPS | Prueba de acceso |
| 10 | Registro de contenedores | 1 | fuente central de logs por entorno | Inspección de logs |
| 11 | Copias de configuración | 1 | conjunto versionado | Revisión del repositorio |
| 12 | Compatibilidad de despliegue | Linux + Docker Compose v2 o equivalente | plataforma | Prueba de despliegue |

### 3.3 Licenciamiento y obligaciones

Docker Engine, Docker Compose y Nginx deben verificarse individualmente según versión y edición. Se conservarán avisos y licencias aplicables. El costo cero de licencia de un componente abierto no significa costo cero de infraestructura, operación, soporte o administración.

## 4. Ficha 3 - Infraestructura: servidor de aplicación

### 4.1 Identificación

| Campo | Valor |
|---|---|
| Identificador | HW-01 |
| Nombre | Servidor cloud de aplicación SIGMAVITAL |
| Tipo | Instancia virtual de cómputo |
| Descripción | Ejecuta proxy web, API Laravel, WebSockets y workers |
| Cantidad | 1 |
| Unidad de cantidad | Instancia virtual |
| Escenario | B como supuesto de planificación del equipo |
| Ubicación | Región cloud por seleccionar |
| Estándares | HTTPS/TLS y controles de red definidos en G2 |
| Garantía / soporte | Según proveedor y plan contratado; por cotizar |
| Compatibilidad | Linux Server, Docker, PHP 8.3, Laravel 11 y Nginx |
| Observaciones | No se exige una marca; DigitalOcean Basic es candidato de comparación en B1 y usa CPU compartida; probar rendimiento antes de producción |

### 4.2 Características técnicas medibles

| N.º | Característica | Valor | Unidad | Método de verificación |
|---:|---|---:|---|---|
| 1 | CPU | 4 | vCPU | Panel del proveedor / `lscpu` |
| 2 | Memoria RAM | 8 | GiB | Panel del proveedor / `free -h` |
| 3 | Almacenamiento SSD de instancia | ≥ 160 | GB | Panel del proveedor / `lsblk` |
| 4 | Transferencia incluida de referencia | ≥ 5 | TB/mes | Plan contratado / panel |
| 5 | Puerto público | 443 | TCP | Escaneo externo |
| 6 | Puerto de base de datos público | 0 | puertos | Escaneo externo y firewall |
| 7 | Concurrencia objetivo del sistema | 30 | usuarios simultáneos | Prueba de carga integrada |
| 8 | Ancho de banda de referencia de sede | 50 | Mbps | Prueba de conectividad |
| 9 | Política de reinicio | Automática ante fallo de proceso | política | Prueba controlada |
| 10 | Monitoreo | CPU, RAM, disco, red y procesos | 5 grupos de métricas | Panel/logs |
| 11 | Copias de configuración | Diaria y versionada | copia/día | Revisión de tarea y logs |
| 12 | Comunicación con BD | Red privada | TCP/3306 | Revisión de reglas de red |

## 5. Ficha 4 - Infraestructura: servidor de base de datos

### 5.1 Identificación

| Campo | Valor |
|---|---|
| Identificador | HW-02 |
| Nombre | Servidor cloud de base de datos SIGMAVITAL |
| Tipo | Instancia virtual de cómputo y almacenamiento |
| Descripción | Aloja MySQL 8.0/InnoDB y la persistencia relacional |
| Cantidad | 1 |
| Unidad de cantidad | Instancia virtual |
| Escenario | B como supuesto de planificación del equipo |
| Ubicación | Red privada / región cloud por seleccionar |
| Estándares | MySQL protocol, controles de acceso y protección de datos |
| Garantía / soporte | Según proveedor y plan contratado; por cotizar |
| Compatibilidad | MySQL 8.0, InnoDB, conectividad privada desde aplicación |
| Observaciones | La base de datos no se expone directamente a Internet; validar CPU compartida/dedicada mediante prueba de carga |

### 5.2 Características técnicas medibles

| N.º | Característica | Valor | Unidad | Método de verificación |
|---:|---|---:|---|---|
| 1 | CPU | 4 | vCPU | Panel del proveedor / `lscpu` |
| 2 | Memoria RAM | 8 | GiB | Panel del proveedor / `free -h` |
| 3 | Almacenamiento SSD provisionado | ≥ 160 | GB | Panel del proveedor / `lsblk` |
| 4 | Motor de base de datos | MySQL 8.0 | versión | `SELECT VERSION()` |
| 5 | Motor de almacenamiento | InnoDB | motor | Consulta de tablas |
| 6 | Puerto de escucha | 3306 | TCP privado | Revisión de configuración |
| 7 | Acceso público a DB | 0 | accesos directos | Escaneo externo / firewall |
| 8 | Usuarios concurrentes de referencia | 30 | usuarios de aplicación | Prueba de carga y métricas |
| 9 | RPO | ≤ 24 | horas | Simulación de pérdida/restauración |
| 10 | RTO | ≤ 4 | horas | Prueba cronometrada de recuperación |
| 11 | Retención de respaldos | 30 | copias consecutivas | Inventario de objetos y política |
| 12 | Verificación de restauración | Trimestral | prueba | Acta de restauración |

## 6. Trazabilidad entre fichas

| Ficha | Componente | Fuente principal | Partida presupuestal |
|---|---|---|---|
| SW-01 | SIGMAVITAL | G1, G2-P1 y G2-P2 | Talento humano / mantenimiento |
| SW-02 | Docker, Compose y Nginx | G2-P1 despliegue | Infraestructura / operación |
| HW-01 | Servidor de aplicación | G2-P1 despliegue y B1 | Infraestructura cloud, nodo aplicación |
| HW-02 | Servidor de base de datos | G2-P1 despliegue y G2-P2 datos | Infraestructura cloud, nodo BD |

## 7. Limitaciones y validaciones pendientes

1. Confirmar con el instructor la variante que corresponde al aprendiz. La Variante B se mantiene solo como supuesto del equipo.
2. Obtener cotizaciones finales y verificar región, transferencia, impuestos, soporte y SLA.
3. Ejecutar pruebas de carga con 30 usuarios concurrentes.
4. Ejecutar pruebas de restauración para demostrar RPO y RTO.
5. Verificar versiones exactas y licencias de todos los componentes.
6. Confirmar la política de respaldo y su consumo real de almacenamiento.
7. No declarar que una característica está implementada o probada mientras no exista evidencia.

**Conclusión:** las cuatro fichas utilizan el mismo formato, incluyen más de seis características medibles cada una y mantienen valores, unidades y métodos de verificación. Los valores son especificaciones de referencia, no resultados de operación.

---
Documento elaborado como evidencia A2 de G3-P1.
