#找到图片路径，并赋值
img_path = r"C:\Users\22873\Downloads\屏幕截图_28-12-2026_212354_np.baicizhan.com.jpeg"

#使用with...as以rb方式，打开路径为filepath的照片并赋值给file
with open(img_path,"rb") as file:

    #read()函数读取file
    image = file.read()

#导入AipImageClassify
from aip import AipImageClassify

#百度自己的aip
APP_ID = "你自己的百度智能体中的APP_ID"
API_KEY = "你自己百度智能体中的API_KEY"
SECRET_KEY = "你自己百度智能体中的SECRET_KEY"
#创建AipImageClassify
client = AipImageClassify(APP_ID,API_KEY,SECRET_KEY)

#调用动物识别接口
ending = client.animalDetect(image)

#从返回的一系列字典里提取出name
if "result" in ending :
    animal = ending["result"][0]["name"]

print(animal)