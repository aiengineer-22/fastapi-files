from fastapi import FastAPI, UploadFile, File, HTTPException
import os 

hehe = FastAPI(title="File Uploads")

allowed_extensions = ['.png', '.jpg', '.jpeg']

@hehe.get('/')
def root():
    return "yeppp!! Im working"

@hehe.post('/upload')
def any_upload(file: UploadFile = File()):
    return {"file ka naam": file.filename}


@hehe.post('/imageupload')
def images_upload(file: UploadFile = File()):
    file_extension = os.path.splitext(file.filename)[1].lower()
    if file_extension in allowed_extensions:
        return {"file ka naam": file.filename}
    raise HTTPException(status_code= 400, detail= "Only png, jpg, jpeg allowed. Please upload correct file")