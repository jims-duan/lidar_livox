import open3d as otd
import glob
import os

# 获取当前目录下所有的 pcd 文件
pcd_files = glob.glob("*.pcd")
# 排除掉可能已经生成的输出文件
pcd_files = [f for f in pcd_files if "global_map" not in f and "output" not in f]

print(f"找到 {len(pcd_files)} 个分块点云文件，开始拼接...")

combined_cloud = otd.geometry.PointCloud()

for i, file in enumerate(sorted(pcd_files)):
    print(f"正在读取第 [{i+1}/{len(pcd_files)}] 个文件: {file}")
    try:
        # 读取点云
        pcd = otd.io.read_point_cloud(file)
        # 拼接到全局大点云中
        combined_cloud += pcd
    except Exception as e:
        print(f"文件 {file} 读取失败，已跳过。错误原因: {e}")

print("所有文件拼接完成，正在进行 10cm 体素降采样瘦身...")
# 降采样：0.1 代表 10cm 立方体，可根据需要调整
downsampled_cloud = combined_cloud.voxel_down_sample(voxel_size=0.1)

output_name = "global_map.pcd"
print(f"正在保存最终地图到: {output_name} ...")
# 写入标准的 PCD 文件，这样 CloudCompare 和 FUEL 都能完美识别
otd.io.write_point_cloud(output_name, downsampled_cloud, write_ascii=False)
print("✨ 恭喜！全局大地图制作成功！")
