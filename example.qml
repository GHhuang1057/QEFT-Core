<?xml version="1.0" encoding="UTF-8"?>
<qeft_config>
    <fh_tool = "fh_loader.exe"></fh_tool> <!-- 使用的刷机工具种类（目前就这一个） -->
    <loader = "./loader.elf"></loader> <!-- 引导文件路径 -->
    <file_download = "yes"> <!-- 是否下载文件来刷机，yes为下载，no为不下载 -->
        <file>
            <pwd = "None"></pwd> <!-- 文件解密所使用的程序路径，None为不使用 -->
            <url>https://example.com/system.img</url>
            <name>system.img</name>
            <md5>None</md5> <!-- 下载文件的md5值，用于校验，None为不检验 -->
            <save_path>./system.img</save_path>
        </file>
        <file>
            <pwd = "None"></pwd> <!-- 文件解密所使用的程序路径，None为不使用 -->
            <url>https://example.com/vendor.img</url>
            <name>vendor.img</name>
            <md5>None</md5> <!-- 下载文件的md5值，用于校验，None为不检验 -->
            <save_path>./vendor.img</save_path>
        </file>
        <file>
            <pwd = "None"></pwd> <!-- 文件解密所使用的程序路径，None为不使用 -->
            <url>https://example.com/vbmeta.img</url>
            <name>vbmeta.img</name>
            <md5>None</md5> <!-- 下载文件的md5值，用于校验，None为不检验 -->
            <save_path>./vbmeta.img</save_path>
        </file>
        <file>
            <pwd = "None"></pwd> <!-- 文件解密所使用的程序路径，None为不使用 -->
            <url>https://example.com/boot.img</url>
            <name>boot.img</name>
            <md5>None</md5>
            <save_path>./boot.img</save_path>
        </file>
    </file_download>
    <local_file_path = "no">
        <file_type = "auto"> <!-- 自动识别文件类型，可以输入zip/img/auto,zip会自动解压 -->
            <!-- 这是本地文件刷机
            <pwd = "None"></pwd>
            <name>system.img</name>
            <path = "./system.img"></path>
            -->
        </file>
    </local_file_path>
    <flash_action>
        <name = "vbmeta" action = "write" i_image = "vbmeta.img"></name>
        <name = "system" action = "write" i_image = "system.img"></name>
        <name = "vendor" action = "write" i_image = "vendor.img"></name>
        <name = "boot" action = "write" i_image = "boot.img"></name>
        <name = "userdata" action = "format" i_image = "None" format = "ext4"></name>
    </flash_action>
    <i_image>example.img</i_image>
    <o_image>example.img</o_image>
</qeft_config>