from selenium.webdriver.common.by import By
from base.page_base import BasePage
import time


class PageCreditReview(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

        # 贷款管理
        self.loan_manager = (By.LINK_TEXT, "借款管理")
        self.limit_manager = (By.XPATH, "//*[@id='sidebar']/ul/li[5]/a")

        # 贷款审核
        self.app_review = (By.XPATH, "//*[@id='sidebar']/ul/li[5]/ul/li[2]/a")

        # 搜索
        self.frame1 = (By.ID, "iframe_box")
        self.search_phone = (By.NAME, "member_name")   # 用户手机
        self.search_btn = (By.CSS_SELECTOR, "body > div:nth-child(2) > div.src_box.ng-scope > div > ul > li.srcbtn_box > input") # 搜索按钮

        # 选中第一条申请
        self.select_rec = (By.XPATH, "//tbody/tr[1]/td[2]")   # 选第一条
        self.review_btn = (By.XPATH, "//li[1]/a/span")        # 审核按钮

        # 审核弹窗
        self.frame2 = (By.CSS_SELECTOR, "#xubox_iframe1")
        self.pass_btn = (By.CSS_SELECTOR, ".ace.ng-pristine.ng-untouched.ng-valid")  # 通过
        self.note = (By.CSS_SELECTOR, "tr:nth-child(6) > td:nth-child(2) > div > textarea")  # 审核备注
        self.code = (By.NAME, "valicode")   # 验证码
        self.submit_btn = (By.CSS_SELECTOR, "body > div:nth-child(2) > form > table > tbody > tr:nth-child(8) > td.profile-info-value.ng-scope > input.dybtn.dybtn-save")   # 提交按钮

        # 审核完成后的验证
        self.app_rec = (By.LINK_TEXT, "额度申请记录")   # 额度申请记录
        self.status = (By.CSS_SELECTOR, "select[name='status']")   # 状态
        self.rec_list = (By.CSS_SELECTOR, "body > div:nth-child(2) > div.info_list > table > tbody > tr:nth-child(1) > td:nth-child(6)")  # 记录列表

        # 断言需要的元素
        # 审核记录
        self.app_rec = (By.LINK_TEXT, "额度申请记录")  # 额度申请记录
        self.status = (By.CSS_SELECTOR, "select[name='status']")  # 状态
        self.rec_list = (By.CSS_SELECTOR, "body > div:nth-child(2) > div.info_list > table > tbody > tr:nth-child(1) > td.status > span")


    def review(self):
        """贷款管理 -> 额度管理"""
        time.sleep(2)
        self.base_click(self.loan_manager)
        self.base_click(self.limit_manager)
        self.base_click(self.app_review)

    def search_record(self, phone):
        """贷款审核 -> 搜索"""
        time.sleep(2)
        self.base_switch_frame(self.frame1)
        self.base_input(self.search_phone, phone)
        self.base_click(self.search_btn)

    def select_record(self):
        """选中第一条记录"""
        time.sleep(2)
        self.base_click(self.select_rec)
        self.base_click(self.review_btn)

    def review_commit(self, note, code):
        """审核通过"""
        self.base_switch_frame(self.frame2)
        time.sleep(2)
        self.base_click(self.pass_btn)
        self.base_input(self.note, note)
        self.base_input(self.code, code)
        self.base_click(self.submit_btn)


    def application_record(self, phone, status="通过"):
        """ 额度申请记录"""
        self.base_default_frame()  # 退出当前frame
        self.base_click(self.app_rec)
        self.base_switch_frame(self.frame1)
        self.base_input(self.search_phone, phone)
        self.base_select_list(self.status, status)
        self.base_click(self.search_btn)

    def get_success_result(self):
        """ 获取成功结果"""
        time.sleep(1)
        result = self.fd_element(self.rec_list).text
        return result

