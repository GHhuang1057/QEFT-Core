import argparse
import sys
import os
import re
import subprocess

VERSION = '1.0.0'

thisdir = os.path.dirname(os.path.abspath(__file__))

def save_log(log_path, content):
    try:
        with open(log_path, 'a', encoding='utf-8') as f:
            f.write(content + '\n')
        print(f"日志已保存到: {log_path}")
    except Exception as e:
        print(f"保存日志失败: {e}")

def get_9008_port():
    cmd = 'powershell "Get-WmiObject Win32_PnPEntity | Select-Object Name, DeviceID | Format-List"'
    result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    
    if result.returncode != 0 or not result.stdout:
        return None

    pattern = r"Name\s*:\s*(.*?Qualcomm.*?9008.*?)\nDeviceID\s*:\s*(.*?COM\d+)"
    matches = re.findall(pattern, result.stdout, re.IGNORECASE)
    
    if matches:
        port_match = re.search(r"COM\d+", matches[0][1], re.IGNORECASE)
        if port_match:
            return port_match.group(0)
    
    return None

def flash_image_with_loader(loader_path, name, image_path):
    print(f"开始刷入镜像...")
    print(f"  使用引导文件: {loader_path}")
    print(f"  目标分区: {name}")
    print(f"  镜像文件: {image_path}")
    port = get_9008_port()
    if port:
        os.system(f"{thisdir}/res/QSaharaServer.exe -p \\.\{port} -s {thisdir}{loader_path}")
        os.system(f"{thisdir}/res/fh_loader.exe --port=\\.\{port} --sendimage={thisdir}{image_path} --search_patch={thisdir}/work/local --noprompt")
    else:
        print("未找到9008端口，无法刷入镜像")
    print("镜像刷入完成")

def process_config(config_path):
    print(f"处理配置文件: {config_path}")
    # TODO 实现按配置工作流文件刷入逻辑

def readback_image(image_path):
    print(f"回读镜像到: {image_path}")
    # TODO 实现回读镜像逻辑
    print("镜像回读完成")

def process_partition(name):
    print(f"处理分区: {name}")
    # TODO 实现按分区名刷入逻辑

def process_xml(xml_path):
    print(f"处理XML文件: {xml_path}")
    # TODO 实现按XML刷机逻辑


def parse_arguments():
    parser = argparse.ArgumentParser(description='QEFT Core - 使用fh_loader的便捷调用工具')
    parser.add_argument('--q_config', help='配置脚本工作流文件路径，格式为qml')
    parser.add_argument('--log', help='保存日志的文件路径')
    parser.add_argument('--version', action='store_true', help='显示版本号')
    parser.add_argument('--h', action='store_true', help='显示帮助信息')

    args, unknown = parser.parse_known_args()

    for arg in unknown:
        if arg.startswith(('-', '--')):
            if '==' in arg:
                name, value = arg.split('==', 1)
                name = name.lstrip('-')
                setattr(args, name, value)
            elif '=' in arg:
                name, value = arg.split('=', 1)
                name = name.lstrip('-')
                setattr(args, name, value)
            else:
                name = arg.lstrip('-')
                setattr(args, name, True)

    return args

def main():
    args = parse_arguments()
    if args.h:
        parser = argparse.ArgumentParser(description='QEFT Core - 使用fh_loader的便捷调用工具')
        parser.add_argument('--q_config', help='配置脚本工作流文件路径，格式为qml')
        parser.add_argument('--log', help='保存日志的文件路径')
        parser.add_argument('--version', action='store_true', help='显示版本号')
        parser.add_argument('--h', action='store_true', help='显示帮助信息')
        parser.add_argument('--loader', help='引导文件路径')
        parser.add_argument('--name', help='分区名')
        parser.add_argument('--i_image', help='刷入的镜像文件路径')
        parser.add_argument('--o_image', help='回读的镜像文件路径')
        parser.add_argument('--dirname', help='分区名')
        parser.add_argument('--xml', help='按Xml写入XML文件路径')
        parser.print_help()
        return

    if args.version:
        print(f"QEFT Core 版本: {VERSION}")
        return

    if args.log:
        log_content = f"[{os.path.basename(sys.argv[0])}] 执行参数: {vars(args)}"
        save_log(args.log, log_content)

    if hasattr(args, 'loader') and hasattr(args, 'name') and hasattr(args, 'i_image'):
        flash_image_with_loader(args.loader, args.name, args.i_image)
    elif hasattr(args, 'q_config'):
        process_config(args.q_config)
    elif hasattr(args, 'o_image'):
        readback_image(args.o_image)
    elif hasattr(args, 'dirname'):
        process_partition(args.dirname)
    elif hasattr(args, 'xml'):
        process_xml(args.xml)
    else:
        print("请提供有效的执行参数")
        parser = argparse.ArgumentParser(description='QEFT Core - 使用fh_loader的便捷调用工具')
        parser.add_argument('--q_config', help='配置脚本工作流文件路径，格式为qml')
        parser.add_argument('--log', help='保存日志的文件路径')
        parser.add_argument('--version', action='store_true', help='显示版本号')
        parser.add_argument('--h', action='store_true', help='显示帮助信息')
        parser.add_argument('--loader', help='引导文件路径')
        parser.add_argument('--name', help='分区名')
        parser.add_argument('--i_image', help='刷入的镜像文件路径')
        parser.add_argument('--o_image', help='回读的镜像文件路径')
        parser.add_argument('--dirname', help='分区名')
        parser.add_argument('--xml', help='XML文件路径')
        parser.print_help()

if __name__ == '__main__':
    main()