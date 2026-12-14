"""Cambios de texto de los 5 posts de traspaso (usted + costos oficiales). Fuentes en README.md"""
SRI='https://www.gob.ec/sri/tramites/registro-transferencias-dominio-vehiculos-usados-contratos-compra-venta-otras-modalidades-transferencia'
MOV='https://movidelnor.gob.ec/web/webepm/transferencia-de-dominio/'
G='https://okcars.ec/tramites/traspaso-vehiculo-ecuador-requisitos-pasos/'
def P(t):return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->'
F_NOT=['Compraventa con reconocimiento de firmas (notaría)','Entre $20 y $40','Comprador (negociable)']
F_1=['Impuesto a la transferencia de dominio (SRI)','1 % del precio del contrato o del avalúo, el mayor','Comprador']
F_TAS=['Tasa de traspaso en la agencia de tránsito','Entre $7 y $13, según la ciudad','Comprador']
F_MAT=['Nueva matrícula a nombre del comprador','Alrededor de $22','Comprador']
F_GRA=['Certificado de gravámenes','Entre $5 y $10','Comprador']
F_VEN=[['Multas pendientes','Según cada multa','Vendedor'],['Matrícula del año en curso','Según avalúo','Vendedor']]
CAB=['Concepto','Costo referencial','Quién lo suele pagar']
TABLA=[CAB,F_NOT,F_1,F_GRA,F_TAS,F_MAT]+F_VEN
EJ=[['Precio del auto','Impuesto del 1 %','Trámites (notaría, certificado, tasa y matrícula)','Total aproximado'],
['$8.000','$80','$54 – $85','$134 – $165'],['$15.000','$150','$54 – $85','$204 – $235'],['$25.000','$250','$54 – $85','$304 – $335']]
EJM=[['Precio de la moto','Impuesto del 1 %','Trámites','Total aproximado'],['$800','$8','$54 – $85','$62 – $93'],['$1.500','$15','$54 – $85','$69 – $100'],['$3.000','$30','$54 – $85','$84 – $115']]
NOTA=f'El impuesto del 1 % es el <a href="{SRI}" target="_blank" rel="noopener">que cobra el SRI por la compra de vehículos usados</a>, y se calcula sobre el valor más alto entre el precio del contrato y el avalúo. Los demás valores son referenciales y cambian según la notaría y la ciudad. En Imbabura y Carchi, la <a href="{MOV}" target="_blank" rel="noopener">orden de pago de Movidelnor</a> le da el valor exacto con el número de placa.'
MULTA='Desde que se legaliza el contrato hay 30 días para registrar el traspaso. Pasado ese plazo hay una multa del 5 % del salario básico, que en 2026 son $24,10.'
T={}   # id -> {tabla: {n: filas}, r: [(viejo, nuevo)]}
T[1118]=dict(tabla={0:TABLA},r=[
('pone el auto a tu nombre legalmente. Sin traspaso eres dueño del auto pero no constas en la matrícula — y eso te impide asegurarlo','pone el auto legalmente a su nombre. Sin traspaso usted tiene el auto, pero no consta en la matrícula, y eso le impide asegurarlo'),
('En este artículo vas a tener el mapa completo','Aquí tiene el mapa completo'),
('Esta es información que en los concesionarios formales se hace por ti, pero entender el flujo igual te conviene.','En un concesionario formal esa gestión la hace el equipo, pero igual le conviene entenderla.'),
('ante la Agencia Nacional de Tránsito (ANT) y el Servicio de Rentas Internas (SRI)','ante el Servicio de Rentas Internas (SRI) y la agencia de tránsito de su cantón (en Ibarra, Movidelnor)'),
('debe hacerse en un plazo razonable después de la compraventa.','debe registrarse dentro de los 30 días posteriores a la firma del contrato.'),
('Es importante diferenciar tres documentos','Conviene diferenciar tres documentos'),
('los necesitas todos para que el auto sea legalmente tuyo','los necesita todos para que el auto sea legalmente suyo'),
('Documentos que debes pedir al vendedor','Documentos que debe pedir al vendedor'),
('(verifica que no haya','(verifique que no haya'),
('<strong>SOAT u otro seguro obligatorio</strong> al día','<strong>SPPAT al día</strong> (el seguro obligatorio que reemplazó al SOAT; se paga junto con la matrícula)'),
('no firmes la compraventa','no firme la compraventa'),
('Algunos cantones exigen reconocimiento de firmas ante notario o juez de paz. Conserva siempre el original.','Las firmas se reconocen ante notario, y la notaría envía la información al SRI. Conserve siempre el original.'),
('se debe regularizar antes del traspaso. El SRI no autoriza traspaso con impuestos pendientes.','se debe regularizar antes del traspaso. Con la matrícula al día, el comprador paga en el banco el 1 % por la transferencia de dominio.'),
('Paso 3: solicitud de traspaso en la ANT','Paso 3: solicitud de traspaso en la agencia de tránsito'),
('en la agencia de la ANT correspondiente al cantón. Hoy gran parte del trámite es digital y se inicia desde el portal web; sin embargo, hay etapas que aún requieren','en la agencia de tránsito del cantón. En Ibarra se genera la orden de pago y se saca turno en la página de Movidelnor, 24 horas después de pagar; la entrega de documentos todavía requiere'),
('emisión de la matrícula a tu nombre','emisión de la matrícula a su nombre'),
('pagas las tasas correspondientes y la ANT emite la matrícula con tu nombre','usted paga las tasas correspondientes y la agencia emite la matrícula con su nombre'),
('<p>Los valores son referenciales y pueden cambiar entre cantones. Confírmalos en la agencia ANT de tu zona o pídele al concesionario formal que te indique el monto exacto antes de iniciar.</p>',f'<p>{NOTA}</p>\n<!-- /wp:paragraph -->\n\n<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">Cuánto sale en total: tres ejemplos</h3>\n<!-- /wp:heading -->\n\n@@EJ@@\n\n<!-- wp:paragraph -->\n<p>Los ejemplos suponen que el precio del contrato es mayor que el avalúo del SRI, y no incluyen deudas del vendedor. {MULTA}</p>'),
('el traspaso ANT suele completarse','el traspaso suele completarse'),
('sin firma de cesión de derechos, la ANT no procesa el cambio','sin su firma, la agencia no procesa el cambio'),
('revisa todos los documentos del vendedor antes de pagar. Cuando compras en un concesionario formal, gran parte del trámite la asume el equipo y tú firmas al final con la matrícula ya emitida a tu nombre.','revise todos los documentos del vendedor antes de pagar. Cuando compra en un concesionario formal, gran parte del trámite la asume el equipo.'),
('Si quieres dar el siguiente paso','Si quiere dar el siguiente paso'),
('Las tasas, certificados y emisión de matrícula nueva corren por su cuenta.','El impuesto del 1 %, las tasas, los certificados y la matrícula nueva corren por su cuenta.'),
('¿Puedo manejar el auto antes','¿Puedo manejar el auto antes'),
('portes la compraventa firmada','lleve consigo la compraventa firmada'),
('Si tienes la compraventa firmada con todos los datos, puedes intentar','Si tiene la compraventa firmada con todos los datos, puede intentar'),
('acompañamiento del traspaso ante la ANT. Tú firmas y recoges tu nueva matrícula sin pelearte con ventanillas.','acompañamiento del traspaso ante la agencia de tránsito.'),
])
T[1408]=dict(tabla={0:TABLA},r=[
('no te convierte en propietario. Lo que te convierte','no lo convierte en propietario. Lo que lo convierte'),
('no puedes venderlo, ni asegurarlo correctamente a tu nombre, ni acreditar que es tuyo','no puede venderlo, ni asegurarlo correctamente a su nombre, ni acreditar que es suyo'),
('<strong>Pagar el impuesto correspondiente</strong> a la transferencia de dominio.','<strong>Pagar el impuesto a la transferencia de dominio:</strong> el 1 % del precio del contrato o del avalúo, el que sea mayor. Se paga en el banco, con la matrícula ya al día.'),
('entidad competente de matriculación de tu provincia','agencia de tránsito de su cantón (en Ibarra, Movidelnor)'),
('Los valores varían por provincia y por avalúo, así que conviene confirmarlos antes en la entidad correspondiente. Como referencia general, un traspaso completo sobre un vehículo de gama media suele moverse entre $80 y $200 sumando todo.',NOTA+' En un auto de $15.000, el comprador paga $150 de impuesto y entre $54 y $85 en trámites: entre $204 y $235 en total.'),
('sobre quién cubre $150','sobre quién cubre $200'),
('Si dejas una reserva','Si deja una reserva'),('Si detectas uno','Si detecta uno'),
('es tu respaldo','es su respaldo'),('si el auto que entregas forma','si el auto que entrega forma'),('entregar tu auto como parte de pago','entregar su auto como parte de pago'),
('</strong> a tu nombre, o contratarlo','</strong> a su nombre, o contratarlo'),('matriculación</strong> de tu provincia','matriculación</strong> de su provincia'),
('si es tu primera compra','si es su primera compra'),('primero que te ofrezcan','primero que le ofrezcan'),
('si vives en Otavalo, Atuntaqui o Cayambe y compras en Ibarra, confirma en qué','si vive en Otavalo, Atuntaqui o Cayambe y compra en Ibarra, confirme en qué'),('matriculación te toca','matriculación le toca'),
('Conviene hacerlo de inmediato. Cada día que pasa',MULTA+' Y mientras tanto'),
('¿Compraste y no sabes cómo seguir?','¿Compró y no sabe cómo seguir?'),('Escríbenos por WhatsApp</a> y te orientamos','Escríbanos por WhatsApp</a> y lo orientamos'),
])
T[1604]=dict(tabla={0:TABLA},r=[
('El nombre formal del trámite en la Agencia Nacional de Tránsito es traspaso de dominio','El nombre formal del trámite es transferencia o traspaso de dominio'),
('Sumando los rubros fijos, un comprador suele gastar entre 55 y 100 dólares. Los valores son referenciales y cambian entre cantones y notarías. Confirmalos en la agencia de tránsito de tu zona antes de iniciar el trámite.','Sumando notaría, certificado, tasa y matrícula, el comprador suele gastar entre $54 y $85, más el impuesto del 1 %. En un auto de $15.000 son $150 de impuesto: entre $204 y $235 en total. '+NOTA),
('el trámite en la ANT suele','el trámite en la agencia suele'),
('la ANT no procesa nada','la agencia no procesa nada'),
('esto no es tu problema','esto no es su problema'),('por tu cuenta','por su cuenta'),
('el auto que te interesa','el auto que le interesa'),('no descartes la compra','no descarte la compra'),('Lo que sí te recomendamos','Lo que sí le recomendamos'),
('Si querés el procedimiento','Si quiere el procedimiento'),('de quien te lo vendió','de quien se lo vendió'),
('las multas que generes','las multas que usted genere'),('tu trámite se complica','su trámite se complica'),
('El plazo razonable para completar el traspaso es de días, no de meses.',MULTA),('tomalo como','tómelo como'),
('El nombre formal del trámite en la ANT es traspaso de dominio','El nombre formal del trámite es traspaso de dominio'),
('Sumando notaría, certificado de gravámenes y tasa de la ANT, el comprador suele gastar entre 55 y 100 dólares. A eso se agregan multas','El comprador paga el 1 % del precio o del avalúo, el que sea mayor, más unos $54 a $85 entre notaría, certificado, tasa y matrícula. En un auto de $15.000 son entre $204 y $235. Aparte van las multas'),
('el comprador cubre notaría, certificado y tasa de la ANT','el comprador cubre el impuesto del 1 %, la notaría, el certificado y la tasa'),
('Si preferís comprar con el trámite ya resuelto, mirá el','Si prefiere comprar con el trámite ya resuelto, mire el'),('o escribinos al','o escríbanos al'),
])
T[1615]=dict(tabla={0:[['Concepto','Costo referencial en moto'],['Reconocimiento de firmas en notaría','Entre $20 y $40'],['Impuesto a la transferencia de dominio (SRI)','1 % del precio del contrato o del avalúo, el mayor'],['Certificado de gravámenes','Entre $5 y $10'],['Tasa de traspaso en la agencia de tránsito','Entre $7 y $13, según la ciudad'],['Nueva matrícula','Alrededor de $22']]},r=[
('se hace en la Agencia Nacional de Tránsito, requiere','se hace en la agencia de tránsito de su cantón (en Ibarra, Movidelnor), requiere'),
('Los rubros son los mismos que en un vehículo: reconocimiento de firmas en notaría, certificado de gravámenes, tasa de traspaso y emisión de matrícula. Las tarifas notariales y las tasas se calculan sobre el avalúo, y como una moto vale bastante menos que un auto, el total suele quedar por debajo.','Traspasar una moto cuesta, como referencia, <strong>entre $60 y $115</strong>, según su precio y la ciudad. Los rubros son los mismos que en un auto; lo que baja es el impuesto, porque es el 1 % del valor y una moto vale menos.'),
('<p>Los valores son referenciales y cambian entre cantones y notarías. Confirmalos en la agencia de tránsito de tu zona antes de iniciar el trámite. En motos de avalúo bajo, la diferencia frente a un auto se nota sobre todo en los impuestos, no en los rubros fijos de notaría.</p>',f'<p>{NOTA}</p>\n<!-- /wp:paragraph -->\n\n@@EJM@@\n\n<!-- wp:paragraph -->\n<p>Los ejemplos suponen que el precio del contrato es mayor que el avalúo, y no incluyen multas ni matrículas atrasadas. {MULTA}</p>'),
('Acá está el riesgo','Aquí está el riesgo'),
('pedí la matrícula y comprobá que','pida la matrícula y compruebe que'),('persona que te está vendiendo','persona que le está vendiendo'),
('no se leen, no avances','no se leen, no avance'),('Consultalas por placa','Consúltelas por placa'),('y aun así te lo contamos','y aun así se lo contamos'),
('Si tu caso es una moto, el trámite lo vas a hacer por tu cuenta y con esta guía deberías tener','Si su caso es una moto, el trámite lo hará por su cuenta y con esta guía debería tener'),
('Si en algún momento das el salto','Si en algún momento da el salto'),('vas a encontrar unidades','va a encontrar unidades'),
('Si vas a comprar una moto','Si va a comprar una moto'),('puede dejarte sin nada','puede dejarlo sin nada'),('legalmente no te pertenece','legalmente no le pertenece'),
('Los rubros son los mismos que en un auto —notaría, certificado de gravámenes, tasa de traspaso y matrícula— pero calculados sobre un avalúo menor, así que el total suele quedar por debajo. Los valores cambian entre cantones y notarías.','Como referencia, entre $60 y $115. Incluye notaría ($20 a $40), certificado de gravámenes ($5 a $10), tasa de traspaso ($7 a $13), nueva matrícula (unos $22) y el 1 % del precio o del avalúo para el SRI. En una moto de $1.500, ese impuesto es de $15.'),
('No se puede traspasar a tu nombre','No se puede traspasar a su nombre'),
('¿Estás pensando en cambiar la moto por un auto? Escribinos al','¿Está pensando en cambiar la moto por un auto? Escríbanos al'),('y te decimos qué opciones','y le decimos qué opciones'),('También podés revisar','También puede revisar'),
])
T[1841]=dict(tabla={0:[['Rubro','Quién lo paga normalmente','Costo referencial'],['Reconocimiento de firmas en notaría','Comprador','Entre $20 y $40'],['Impuesto del 1 % a la transferencia (SRI)','Comprador','1 % del precio o del avalúo, el mayor'],['Certificado de gravámenes','Comprador','Entre $5 y $10'],['Tasa de traspaso en la agencia','Comprador','Entre $7 y $13'],['Nueva matrícula','Comprador','Alrededor de $22'],['Multas de tránsito pendientes','Vendedor','Según cada multa'],['Matrícula del año en curso','Vendedor','Según el vehículo'],['Levantamiento de prenda, si existe','Vendedor','Según la entidad']]},r=[
('el comprador asume los gastos del traspaso: la tasa de la agencia de tránsito,','el comprador asume los gastos del traspaso: el impuesto del 1 %, la tasa de la agencia de tránsito,'),
('No existe una norma que obligue a uno u otro a pagar cada rubro. Lo que hay','El impuesto del 1 % le corresponde al comprador. Para los demás rubros no hay una norma que obligue a uno u otro: lo que hay'),
('Los valores son referenciales y cambian entre cantones y notarías. Confírmelos en la agencia de tránsito de su zona antes de iniciar el trámite.',NOTA),
('La ley fija un plazo para que el comprador registre el traspaso y el retraso tiene recargo. El plazo y el valor del recargo pueden cambiar, así que confírmelos en la agencia de tránsito de su cantón antes de cerrar la venta.',MULTA),
('La plata del traspaso es poca;','La plata del traspaso es poca;'),
('No hay una obligación legal sobre quién paga cada gasto. Es una costumbre','El impuesto del 1 % le corresponde a quien compra. Sobre los demás gastos no hay una obligación legal: es una costumbre'),
('Sumando notaría (entre 20 y 40 dólares), certificado de gravámenes (entre 5 y 10 dólares) y tasa de la agencia (entre 30 y 50 dólares), el trámite básico suele quedar entre 55 y 100 dólares. Varía por cantón.','El comprador paga el 1 % del precio o del avalúo, el que sea mayor, más unos $54 a $85 entre notaría, certificado de gravámenes, tasa y matrícula nueva. En un auto de $15.000 son entre $204 y $235.'),
])
# enlaces a direcciones que no existen -> articulo que si existe
ROTOS={'guias-de-compra/autos-para-trabajar-apps-ecuador':'guias-de-compra/auto-usado-para-trabajar-aplicaciones','guias-de-compra/como-saber-si-auto-fue-chocado':'guias-de-compra/como-saber-si-un-auto-fue-chocado','guias-de-compra/mejor-epoca-comprar-auto-usado-ecuador':'guias-de-compra/comprar-auto-usado-fin-de-ano','guias-de-compra/suv-vs-camioneta-cual-comprar':'modelos-y-comparativas/mejores-suv-usadas-ecuador','guias-de-compra/test-drive-auto-usado-que-revisar':'guias-de-compra/prueba-de-manejo-auto-usado-que-observar','guias-de-compra/valor-reventa-autos-ecuador-marcas':'guias-de-compra/autos-usados-que-mejor-se-revenden-ecuador','seminuevos-ibarra/autos-seminuevos-ibarra-garantia':'seminuevos-ibarra/autos-seminuevos-con-garantia-ibarra-que-cubre','tramites/documentos-comprar-auto-usado-ecuador':'tramites/papeles-antes-de-comprar-auto-usado'}
MOVIDOS={'guias-de-compra/autos-usados-menos-mantenimiento':'modelos-y-comparativas/autos-usados-menos-mantenimiento','guias-de-compra/revision-mecanica-antes-de-comprar-auto':'tramites/revision-mecanica-antes-de-comprar-auto','guias-de-compra/toyota-hilux-usada-ecuador-guia-compra':'modelos-y-comparativas/toyota-hilux-usada-ecuador-guia-compra','modelos-y-comparativas/autos-chinos-usados-ecuador-guia':'guias-de-compra/autos-chinos-usados-ecuador-guia','modelos-y-comparativas/autos-hibridos-usados-ecuador':'guias-de-compra/autos-hibridos-usados-ecuador','modelos-y-comparativas/camionetas-diesel-usadas-ecuador':'guias-de-compra/camionetas-diesel-usadas-ecuador'}

# autos que ya no estan publicados (Crosstrek, Captiva, Tucson iX)
F='https://okcars.ec/vehiculos-okcars/';SUB=F+'subaru-crosstrek-ac-2-0-5p-4x4-ta-hybrid/';CAP=F+'chevrolet-captiva-ltz-turbo-5pas-ac-1-5-5p-4x2-tm/';TIX=F+'tucson-ix-gl-5p-4x2-2-0-ta-ac/'
SEL=f'<a href="{F}kia-seltos-1-6-t-a/">Kia Seltos 2021</a>';TER=f'<a href="{F}ford-territory-1-5-t-a/">Ford Territory 2022</a>';A=lambda u,x:f'<a href="{u}">{x}</a>'
def aviso(x):return P(f'<strong>Actualización:</strong> la unidad que describe este artículo ya no está en nuestro listado. La guía le sirve como referencia si busca una {x} usada; las unidades disponibles hoy están en el <a href="{F}">listado de vehículos</a>.')+'\n\n'
V={
1597:[(f'Si el consumo es tu prioridad pero preferís menos kilometraje, en el mismo patio está la {A(SUB,"Subaru Crosstrek híbrida")} con 25.000 km, aunque en otro rango de precio. Y si querés entender la categoría completa antes de decidir, escribimos','Si quiere entender la categoría completa antes de decidir, escribimos')],
1602:[(f'La {A(CAP,"Chevrolet Captiva LTZ Turbo")}, en cambio, es manual, y por eso está a $16.000','Un ejemplo: la Chevrolet Captiva LTZ Turbo que tuvimos en el patio era manual, y por eso se publicó a $16.000')],
1596:[(f'La {A(SUB,"ficha completa está acá")} y el resto del inventario en el <a href="{F}">listado de vehículos</a>.',f'El inventario disponible está en el <a href="{F}">listado de vehículos</a>.'),('Si querés probarla, escribí al','Si busca una parecida, escríbanos al'),('y la dejamos lista.','y le avisamos cuando llegue.'),('quiero%20agendar%20una%20prueba%20de%20manejo%20de%20la%20Subaru%20Crosstrek%20de%20OKCars.','busco%20una%20Subaru%20Crosstrek%20o%20una%20SUV%204x4%20parecida.')],
1605:[(f'la {A(SUB,"Subaru Crosstrek 2024")} tiene apenas 25.000 kilómetros, y la ','la '),('Changan Hunter 2026</a> tiene 4.500.','Changan Hunter 2026</a> tiene apenas 4.500 kilómetros.')],
1593:[(f'La {A(CAP,"ficha de la Captiva")} y el <a href="{F}">listado completo de vehículos</a> están en el sitio.',f'El <a href="{F}">listado completo de vehículos</a> está en el sitio.'),('Si manejás mecánico y querés probarla, escribí al','Si busca una parecida, escríbanos al'),('quiero%20agendar%20una%20prueba%20de%20manejo%20de%20la%20Chevrolet%20Captiva%20Turbo%20de%20OKCars.','busco%20una%20Chevrolet%20Captiva%20Turbo%20o%20una%20SUV%20parecida.'),(f'Frente al {A(TIX,"Tucson del 2011")}, la Captiva es diez años más nueva y tiene una fracción de sus kilómetros, por un precio parecido. Frente al ','Frente al ')],
1600:[(f'la {A(SUB,"Subaru Crosstrek")} del 2024 es la única con tracción a las cuatro ruedas permanente. La <a','la <a'),('diésel también es 4x4, para quien','diésel es 4x4, para quien')],
1613:[(f'Con tracción real, la {A(SUB,"Subaru Crosstrek")}.',f'Con tracción 4x4, la {A(F+"byd-tang-ac-5p-4x4-ta-ev/","BYD Tang")} eléctrica del 2024 a $45.000.')],
1606:[(f'el {A(TIX,"Hyundai Tucson iX 2011")} o la {A(CAP,"Chevrolet Captiva LTZ Turbo")}',f'el {SEL} o el {TER}')],
1610:[(f' La {A(SUB,"Subaru Crosstrek")} suma tracción a las cuatro ruedas.',''),('hay tres opciones que cubren','hay dos opciones que cubren')],
1595:[(f'el {A(TIX,"Hyundai Tucson 2011")} con 186.604 km a $16.500, o la {A(CAP,"Chevrolet Captiva 2022")} con solo 49.725 km a $16.000, bastante más nueva.',f'el {SEL} con 64.560 km o el {TER} con 67.000 km, los dos a $20.500 y bastante más nuevos.')],
}
AVISO={1596:'Subaru Crosstrek',1593:'Chevrolet Captiva Turbo'}
FUERA=('Hyundai Tucson iX',)                    # filas de autos ya no publicados
FUERA_EN={1610:('Subaru Crosstrek',),1601:('Chevrolet Captiva',)}
