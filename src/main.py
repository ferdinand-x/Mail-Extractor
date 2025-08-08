import win32com.client
import pandas as pd
import os


def extract_emails_to_excel(output_file="邮件存档.xlsx", max_emails=1000):
    """
    读取Outlook收件箱邮件，提取标题和正文保存到Excel
    :param output_file: 输出Excel文件名
    :param max_emails: 最大读取邮件数量（防内存溢出）
    """
    try:
        # 1. 连接Outlook
        outlook = win32com.client.Dispatch("Outlook.Application").GetNamespace("MAPI")
        inbox = outlook.GetDefaultFolder(6)  # 6=收件箱[1,4](@ref)
        messages = inbox.Items
        messages.Sort("[ReceivedTime]", True)  # 按时间倒序排序[2](@ref)

        # 2. 提取邮件数据
        email_data = []
        for i, msg in enumerate(messages):
            if i >= max_emails:
                break  # 限制处理数量

            try:
                # 提取标题和正文（自动处理编码）
                subject = msg.Subject.strip() or "（无主题）"
                body = msg.Body.strip() or "（无正文）"

                email_data.append({
                    "接收时间": msg.ReceivedTime.strftime("%Y-%m-%d %H:%M"),
                    "发件人": msg.SenderName,
                    "标题": subject[:255],  # 截断超长标题
                    "正文": body[:10000]  # 截断超长正文
                })
            except Exception as e:
                print(f"⚠️ 邮件 {i + 1} 解析失败: {str(e)}")

        # 3. 保存到Excel（自动创建目录）
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        df = pd.DataFrame(email_data)
        df.to_excel(output_file, index=False, engine='openpyxl')

        return f"✅ 成功导出 {len(df)} 封邮件至: {os.path.abspath(output_file)}"

    except Exception as e:
        return f"❌ 致命错误: {str(e)}"


if __name__ == '__main__':
    result = extract_emails_to_excel()
    print(result)