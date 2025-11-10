from flask import Flask
#这里面有个注意点，排查起来比较耗时，就是手动创建templates文件夹以后，那么项目不认可，所以这里需要定义一下template_folder='../templates'，注意是../templates，不是templates
app = Flask(__name__, static_folder='static', static_url_path='', template_folder='../templates')
from app import index