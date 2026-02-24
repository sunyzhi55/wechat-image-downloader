from flask import Flask, render_template, request, jsonify, send_from_directory, send_file
from downloader import download_wechat_images
from pathlib import Path
import zipfile
import io

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/download', methods=['POST'])
def download():
    data = request.json
    url = data.get('url')
    folder = data.get('folder') or "downloads"
    if not url:
        return jsonify({"error": "URL不能为空"}), 400
    try:
        results = download_wechat_images(url, save_folder=folder)
        abs_path = str(Path(folder).resolve())
        return jsonify({
            "success": True,
            "count": len(results),
            "files": results,
            "save_path": abs_path,
            "folder": folder  # 添加这一行以便前端知道保存的文件夹
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/images/<path:filename>')
def serve_image(filename):
    folder = Path("downloads")
    return send_from_directory(folder, filename)

# 添加新的路由用于创建和下载ZIP文件
@app.route('/download_zip', methods=['POST'])
def download_zip():
    try:
        data = request.json
        folder_name = data.get('folder')
        
        if not folder_name or not Path(folder_name).exists():
            return jsonify({"error": "文件夹不存在"}), 400
            
        # 创建内存中的ZIP文件
        memory_file = io.BytesIO()
        with zipfile.ZipFile(memory_file, 'w', zipfile.ZIP_DEFLATED) as zf:
            folder_path = Path(folder_name)
            # 获取最新下载的文件（按修改时间排序）
            image_files = sorted(folder_path.glob("Weixin Image_*.jpg"), 
                               key=lambda x: x.stat().st_mtime, reverse=True)
            
            # 只添加最近下载的文件（最多100个以防止过大）
            for image_file in image_files[:100]:
                zf.write(image_file, image_file.name)
                
        memory_file.seek(0)
        
        # 生成ZIP文件名
        zip_filename = f"wechat_images_{Path(folder_name).name}.zip"
        
        return send_file(
            memory_file,
            mimetype='application/zip',
            as_attachment=True,
            download_name=zip_filename
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5000)