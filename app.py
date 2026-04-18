'''
Programa de descargar videos de youtube
'''
from pytubefix import YouTube
from pytubefix.cli import on_progress
import os

def main() -> None:
    linea(80) 
    enlace = input('Ingresa el enlace del video de youtube')
    
    if not enlace:
        main()
        
    descargar_video(enlace)
    
def linea(largo: int):
        print('=' * largo)
        
def descargar_video(enlace: str) -> None:
    #print('Entre a la función descargar_video()')    
    youtube = YouTube(enlace, on_progress_callback=on_progress)
        
    streams = youtube.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()
    
    linea(80)
    print(f'Titulo del video: {youtube.title}')
    linea(80)
    print(f'Autor del video: {youtube.author}')
    linea(80)
    print(f'Fecha de publicación: {youtube.publish_date}')
    linea(80)
    print('Canales  disponibles:')
    linea(80)
    
    
                
    for stream in streams:
        datos_stream = (
        f'Itag: {stream.itag}'
        f'Resolución: {stream.resolution}'
        f'FPS: {stream.fps}'
            f'Tipo: {stream.mime_type}'
            f'Tamaño: {round(stream.filesize / 1024 / 1024, 2 )} MB'  
        )
        
        print(datos_stream)
            
        linea(80)
        itag_video = input('Itag del stream a descargar:')            
        linea(80)
    
        stream = youtube.streams.get_by_itag(itag_video)
    
        if stream is None:
            print('No se a encontrado el stream para descargar')
            return
    
        try:
            ruta = './descargados/'
            # Crea el directorio descargados si no existe
            os.makedirs(ruta, exist_ok=True)
            stream.download(ruta)
            print('La descarga finalizo exitosamente')
            linea(80)
        except Exception as e:
            print(f'Ha ocurrido un error: {e}') 
    
if __name__ == '__main__':
    main()             