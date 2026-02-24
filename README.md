# 经纬度坐标确定归属街道（优化版）

此程序实现了从大地坐标系转换火星坐标系，并确定此坐标所属街道，最终通过docker实现网络调用。

## 优化特性

✅ **性能提升**：GeoJSON数据缓存，避免重复文件读取  
✅ **健壮性增强**：完善的错误处理和输入验证  
✅ **监控支持**：健康检查接口  
✅ **安全改进**：容器非root用户运行  
✅ **现代化**：Python 3.9 + 最新依赖版本  

## 文件说明

- `jiedaoxyz.py` - 通过geojson边界文件，shapely模块绘制各街道边界，以火星坐标系经纬坐标确定位于哪个街道
- `run.py` - 通过flask实现网络接口调用  
- `CoordinatesConverter.py` - 大地坐标系转火星坐标系
- `requirements.txt` - 依赖包列表
- `Dockerfile` - Docker构建配置

## 用法

### 本地运行
```bash
# 安装依赖
pip install -r requirements.txt

# 运行服务
python run.py

# 测试API
curl "http://localhost:8080/print?p1=121.39&p2=37.52"
```

### Docker部署
```bash
# 构建镜像
docker build -t jdxyz-flask .

# 运行容器
docker run -d -p 8080:8080 --name jdxyz-flask jdxyz-flask
```

### API调用
- **Request**: GET `http://服务器ip:8080/print?p1=经度&p2=纬度`
- **Response**: 街道名称 或 JSON错误信息
- **健康检查**: GET `http://服务器ip:8080/health`

### Excel调用
```
=WEBSERVICE("http://服务器ip:8080/print?"&"p1="&经度&"&"&"p2="&纬度)
```

## 参考资料
- [坐标系转换](https://github.com/ni1o1/CoordinatesConverter.git)