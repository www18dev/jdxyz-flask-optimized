# coding: UTF-8
"""
优化版：添加缓存和错误处理
"""

from shapely.geometry import shape, Point
import geojson
import CoordinatesConverter as cc
import os

# 全局缓存，避免重复读取文件
_GEOJSON_CACHE = {}

def load_geojson_cached(geo_json_path):
    """带缓存的GeoJSON加载"""
    if geo_json_path not in _GEOJSON_CACHE:
        if not os.path.exists(geo_json_path):
            raise FileNotFoundError(f"GeoJSON文件不存在: {geo_json_path}")
        with open(geo_json_path, encoding='utf-8-sig') as f:
            _GEOJSON_CACHE[geo_json_path] = geojson.load(f)
    return _GEOJSON_CACHE[geo_json_path]

def belong(GEO_JSON, lat, lon):
    """判断坐标点属于哪个街道"""
    point = Point(lon, lat)
    for feature in GEO_JSON['features']:
        polygon = shape(feature['geometry'])
        if polygon.contains(point):
            return feature['properties']['name']
    return None

def jiedao(GEO_JSON_PATH, lon, lat):
    """
    查询经纬度坐标所属街道
    :param GEO_JSON_PATH: GeoJSON文件路径
    :param lon: 经度 (WGS84)
    :param lat: 纬度 (WGS84)  
    :return: 街道名称或None
    """
    # 输入验证
    try:
        lon = float(lon)
        lat = float(lat)
    except (ValueError, TypeError):
        raise ValueError("经度和纬度必须是数字")
    
    # 坐标范围检查（中国大致范围）
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError("经纬度超出有效范围")
    
    try:
        # 加载GeoJSON数据（带缓存）
        GEO_JSON = load_geojson_cached(GEO_JSON_PATH)
        
        # 坐标转换：WGS84 -> GCJ02
        gcj_lon, gcj_lat = cc.wgs84togcj02(lon, lat)
        
        # 查询街道归属
        street = belong(GEO_JSON, gcj_lat, gcj_lon)
        return street
        
    except Exception as e:
        raise RuntimeError(f"查询失败: {str(e)}")