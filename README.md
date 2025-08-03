# QEFT Core
<div align="center">
  <img src="QEFT.png" width="200" alt="QEFT Core">
  <h1>QEFT Core</h1>
  <p>Qcom Edl Flash Tool - Core</p>
  <a href="https://www.gnu.org/licenses/gpl-3.0">
    <img src="https://img.shields.io/badge/License-GPLv3-blue.svg" alt="GPL v3">
  </a>
</div>

- Qcom Edl Flash Tool - Core
# 目前bug非常多。且功能十分不完善，请勿使用，正在努力维护完善中
使用fh_loader,更加便捷的调用
已经完成的功能：
- 刷入镜像

---

## 参数列表

- --q_config=={Text} 配置脚本工作流文件路径 --q_config=={Text} 文件格式为qml
- --log=={Text} 保存日志，用法：--log={Text} 其中{Text}为日志文件的路径
- --version 版本号
- --h 帮助信息
- --loader=={Text} 引导文件路径，例：--loader={Text} 其中{Text}为引导文件的路径
- --name=={Text} 分区名，例：--name={Text} 其中{Text}为分区名
- --xml=={Text} xml文件路径，例：--xml={Text} 其中{Text}为xml文件的路径
- --i_image=={Text} 刷入的镜像文件路径，例：--i_image={Text} 其中{Text}为镜像文件的路径
- --o_image=={Text} 回读的镜像文件路径，例：--o_image={Text} 其中{Text}为镜像文件的路径

## 用法（如果是exe则不需要python执行）
~~~
python qeft_core.py --q_config==example.qml #工作流文件
python qeft_core.py --loader==loader.bin --name==super --i_image==super.bin #刷入super映像
python qeft_core.py --loader==loader.bin --name==super --o_image==super.bin #回读super映像(正在实现)
~~~
### 说明
 - ` super.bin ` 回读/刷机的镜像文件路径需要在work/local文件夹下
 - 工作流文件所下载的文件，会保存在work/download文件夹下，下载完成/解密后/解压后会移动到work/local文件夹下
