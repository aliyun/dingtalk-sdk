# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from Tea.model import TeaModel
from typing import Dict, List, Any


class AnalyzeSubjectTransactionRiskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class AnalyzeSubjectTransactionRiskRequest(TeaModel):
    def __init__(
        self,
        contract_id: int = None,
        corp_id: str = None,
        history_end_time: int = None,
        history_start_time: int = None,
        staff_id: str = None,
        subject_unique_code: str = None,
    ):
        # This parameter is required.
        self.contract_id = contract_id
        # This parameter is required.
        self.corp_id = corp_id
        self.history_end_time = history_end_time
        self.history_start_time = history_start_time
        # This parameter is required.
        self.staff_id = staff_id
        # This parameter is required.
        self.subject_unique_code = subject_unique_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_id is not None:
            result['contractId'] = self.contract_id
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.history_end_time is not None:
            result['historyEndTime'] = self.history_end_time
        if self.history_start_time is not None:
            result['historyStartTime'] = self.history_start_time
        if self.staff_id is not None:
            result['staffId'] = self.staff_id
        if self.subject_unique_code is not None:
            result['subjectUniqueCode'] = self.subject_unique_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractId') is not None:
            self.contract_id = m.get('contractId')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('historyEndTime') is not None:
            self.history_end_time = m.get('historyEndTime')
        if m.get('historyStartTime') is not None:
            self.history_start_time = m.get('historyStartTime')
        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')
        if m.get('subjectUniqueCode') is not None:
            self.subject_unique_code = m.get('subjectUniqueCode')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResultAiAnalysisKeyRisks(TeaModel):
    def __init__(
        self,
        evidence: str = None,
        impact: str = None,
        risk_name: str = None,
        suggestion: str = None,
    ):
        self.evidence = evidence
        self.impact = impact
        self.risk_name = risk_name
        self.suggestion = suggestion

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.evidence is not None:
            result['evidence'] = self.evidence
        if self.impact is not None:
            result['impact'] = self.impact
        if self.risk_name is not None:
            result['riskName'] = self.risk_name
        if self.suggestion is not None:
            result['suggestion'] = self.suggestion
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('evidence') is not None:
            self.evidence = m.get('evidence')
        if m.get('impact') is not None:
            self.impact = m.get('impact')
        if m.get('riskName') is not None:
            self.risk_name = m.get('riskName')
        if m.get('suggestion') is not None:
            self.suggestion = m.get('suggestion')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResultAiAnalysis(TeaModel):
    def __init__(
        self,
        key_risks: List[AnalyzeSubjectTransactionRiskResponseBodyResultAiAnalysisKeyRisks] = None,
        limitations: List[str] = None,
        status: str = None,
        summary: str = None,
    ):
        self.key_risks = key_risks
        self.limitations = limitations
        self.status = status
        self.summary = summary

    def validate(self):
        if self.key_risks:
            for k in self.key_risks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['keyRisks'] = []
        if self.key_risks is not None:
            for k in self.key_risks:
                result['keyRisks'].append(k.to_map() if k else None)
        if self.limitations is not None:
            result['limitations'] = self.limitations
        if self.status is not None:
            result['status'] = self.status
        if self.summary is not None:
            result['summary'] = self.summary
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.key_risks = []
        if m.get('keyRisks') is not None:
            for k in m.get('keyRisks'):
                temp_model = AnalyzeSubjectTransactionRiskResponseBodyResultAiAnalysisKeyRisks()
                self.key_risks.append(temp_model.from_map(k))
        if m.get('limitations') is not None:
            self.limitations = m.get('limitations')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('summary') is not None:
            self.summary = m.get('summary')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResultCurrentContract(TeaModel):
    def __init__(
        self,
        acceptance_terms: str = None,
        breach_liability: str = None,
        contract_amount: str = None,
        contract_id: int = None,
        contract_name: str = None,
        contract_subject: str = None,
        contract_type: str = None,
        contract_version: int = None,
        currency: str = None,
        data_status: str = None,
        delivery_terms: str = None,
        dispute_resolution: str = None,
        guarantee_terms: str = None,
        missing_fields: List[str] = None,
        payment_terms: str = None,
        performance_period: str = None,
        termination_terms: str = None,
        transaction_direction: str = None,
    ):
        self.acceptance_terms = acceptance_terms
        self.breach_liability = breach_liability
        self.contract_amount = contract_amount
        self.contract_id = contract_id
        self.contract_name = contract_name
        self.contract_subject = contract_subject
        self.contract_type = contract_type
        self.contract_version = contract_version
        self.currency = currency
        self.data_status = data_status
        self.delivery_terms = delivery_terms
        self.dispute_resolution = dispute_resolution
        self.guarantee_terms = guarantee_terms
        self.missing_fields = missing_fields
        self.payment_terms = payment_terms
        self.performance_period = performance_period
        self.termination_terms = termination_terms
        self.transaction_direction = transaction_direction

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.acceptance_terms is not None:
            result['acceptanceTerms'] = self.acceptance_terms
        if self.breach_liability is not None:
            result['breachLiability'] = self.breach_liability
        if self.contract_amount is not None:
            result['contractAmount'] = self.contract_amount
        if self.contract_id is not None:
            result['contractId'] = self.contract_id
        if self.contract_name is not None:
            result['contractName'] = self.contract_name
        if self.contract_subject is not None:
            result['contractSubject'] = self.contract_subject
        if self.contract_type is not None:
            result['contractType'] = self.contract_type
        if self.contract_version is not None:
            result['contractVersion'] = self.contract_version
        if self.currency is not None:
            result['currency'] = self.currency
        if self.data_status is not None:
            result['dataStatus'] = self.data_status
        if self.delivery_terms is not None:
            result['deliveryTerms'] = self.delivery_terms
        if self.dispute_resolution is not None:
            result['disputeResolution'] = self.dispute_resolution
        if self.guarantee_terms is not None:
            result['guaranteeTerms'] = self.guarantee_terms
        if self.missing_fields is not None:
            result['missingFields'] = self.missing_fields
        if self.payment_terms is not None:
            result['paymentTerms'] = self.payment_terms
        if self.performance_period is not None:
            result['performancePeriod'] = self.performance_period
        if self.termination_terms is not None:
            result['terminationTerms'] = self.termination_terms
        if self.transaction_direction is not None:
            result['transactionDirection'] = self.transaction_direction
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('acceptanceTerms') is not None:
            self.acceptance_terms = m.get('acceptanceTerms')
        if m.get('breachLiability') is not None:
            self.breach_liability = m.get('breachLiability')
        if m.get('contractAmount') is not None:
            self.contract_amount = m.get('contractAmount')
        if m.get('contractId') is not None:
            self.contract_id = m.get('contractId')
        if m.get('contractName') is not None:
            self.contract_name = m.get('contractName')
        if m.get('contractSubject') is not None:
            self.contract_subject = m.get('contractSubject')
        if m.get('contractType') is not None:
            self.contract_type = m.get('contractType')
        if m.get('contractVersion') is not None:
            self.contract_version = m.get('contractVersion')
        if m.get('currency') is not None:
            self.currency = m.get('currency')
        if m.get('dataStatus') is not None:
            self.data_status = m.get('dataStatus')
        if m.get('deliveryTerms') is not None:
            self.delivery_terms = m.get('deliveryTerms')
        if m.get('disputeResolution') is not None:
            self.dispute_resolution = m.get('disputeResolution')
        if m.get('guaranteeTerms') is not None:
            self.guarantee_terms = m.get('guaranteeTerms')
        if m.get('missingFields') is not None:
            self.missing_fields = m.get('missingFields')
        if m.get('paymentTerms') is not None:
            self.payment_terms = m.get('paymentTerms')
        if m.get('performancePeriod') is not None:
            self.performance_period = m.get('performancePeriod')
        if m.get('terminationTerms') is not None:
            self.termination_terms = m.get('terminationTerms')
        if m.get('transactionDirection') is not None:
            self.transaction_direction = m.get('transactionDirection')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationExpenseAmounts(TeaModel):
    def __init__(
        self,
        c_ny: str = None,
        u_sd: str = None,
    ):
        self.c_ny = c_ny
        self.u_sd = u_sd

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.c_ny is not None:
            result['cNY'] = self.c_ny
        if self.u_sd is not None:
            result['uSD'] = self.u_sd
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cNY') is not None:
            self.c_ny = m.get('cNY')
        if m.get('uSD') is not None:
            self.u_sd = m.get('uSD')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationIncomeAmounts(TeaModel):
    def __init__(
        self,
        c_ny: str = None,
        u_sd: str = None,
    ):
        self.c_ny = c_ny
        self.u_sd = u_sd

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.c_ny is not None:
            result['cNY'] = self.c_ny
        if self.u_sd is not None:
            result['uSD'] = self.u_sd
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cNY') is not None:
            self.c_ny = m.get('cNY')
        if m.get('uSD') is not None:
            self.u_sd = m.get('uSD')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationRelatedContracts(TeaModel):
    def __init__(
        self,
        contract_amount: str = None,
        contract_id: int = None,
        contract_name: str = None,
        contract_type: str = None,
        currency: str = None,
        end_date: int = None,
        start_date: int = None,
        transaction_direction: str = None,
    ):
        self.contract_amount = contract_amount
        self.contract_id = contract_id
        self.contract_name = contract_name
        self.contract_type = contract_type
        self.currency = currency
        self.end_date = end_date
        self.start_date = start_date
        self.transaction_direction = transaction_direction

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_amount is not None:
            result['contractAmount'] = self.contract_amount
        if self.contract_id is not None:
            result['contractId'] = self.contract_id
        if self.contract_name is not None:
            result['contractName'] = self.contract_name
        if self.contract_type is not None:
            result['contractType'] = self.contract_type
        if self.currency is not None:
            result['currency'] = self.currency
        if self.end_date is not None:
            result['endDate'] = self.end_date
        if self.start_date is not None:
            result['startDate'] = self.start_date
        if self.transaction_direction is not None:
            result['transactionDirection'] = self.transaction_direction
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractAmount') is not None:
            self.contract_amount = m.get('contractAmount')
        if m.get('contractId') is not None:
            self.contract_id = m.get('contractId')
        if m.get('contractName') is not None:
            self.contract_name = m.get('contractName')
        if m.get('contractType') is not None:
            self.contract_type = m.get('contractType')
        if m.get('currency') is not None:
            self.currency = m.get('currency')
        if m.get('endDate') is not None:
            self.end_date = m.get('endDate')
        if m.get('startDate') is not None:
            self.start_date = m.get('startDate')
        if m.get('transactionDirection') is not None:
            self.transaction_direction = m.get('transactionDirection')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperation(TeaModel):
    def __init__(
        self,
        expense_amounts: AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationExpenseAmounts = None,
        history_data_status: str = None,
        history_end_time: int = None,
        history_start_time: int = None,
        income_amounts: AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationIncomeAmounts = None,
        performance_anomalies: List[str] = None,
        performance_data_status: str = None,
        period_contract_count: int = None,
        related_contracts: List[AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationRelatedContracts] = None,
        total_related_contract_count: int = None,
    ):
        self.expense_amounts = expense_amounts
        self.history_data_status = history_data_status
        self.history_end_time = history_end_time
        self.history_start_time = history_start_time
        self.income_amounts = income_amounts
        self.performance_anomalies = performance_anomalies
        self.performance_data_status = performance_data_status
        self.period_contract_count = period_contract_count
        self.related_contracts = related_contracts
        self.total_related_contract_count = total_related_contract_count

    def validate(self):
        if self.expense_amounts:
            self.expense_amounts.validate()
        if self.income_amounts:
            self.income_amounts.validate()
        if self.related_contracts:
            for k in self.related_contracts:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.expense_amounts is not None:
            result['expenseAmounts'] = self.expense_amounts.to_map()
        if self.history_data_status is not None:
            result['historyDataStatus'] = self.history_data_status
        if self.history_end_time is not None:
            result['historyEndTime'] = self.history_end_time
        if self.history_start_time is not None:
            result['historyStartTime'] = self.history_start_time
        if self.income_amounts is not None:
            result['incomeAmounts'] = self.income_amounts.to_map()
        if self.performance_anomalies is not None:
            result['performanceAnomalies'] = self.performance_anomalies
        if self.performance_data_status is not None:
            result['performanceDataStatus'] = self.performance_data_status
        if self.period_contract_count is not None:
            result['periodContractCount'] = self.period_contract_count
        result['relatedContracts'] = []
        if self.related_contracts is not None:
            for k in self.related_contracts:
                result['relatedContracts'].append(k.to_map() if k else None)
        if self.total_related_contract_count is not None:
            result['totalRelatedContractCount'] = self.total_related_contract_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('expenseAmounts') is not None:
            temp_model = AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationExpenseAmounts()
            self.expense_amounts = temp_model.from_map(m['expenseAmounts'])
        if m.get('historyDataStatus') is not None:
            self.history_data_status = m.get('historyDataStatus')
        if m.get('historyEndTime') is not None:
            self.history_end_time = m.get('historyEndTime')
        if m.get('historyStartTime') is not None:
            self.history_start_time = m.get('historyStartTime')
        if m.get('incomeAmounts') is not None:
            temp_model = AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationIncomeAmounts()
            self.income_amounts = temp_model.from_map(m['incomeAmounts'])
        if m.get('performanceAnomalies') is not None:
            self.performance_anomalies = m.get('performanceAnomalies')
        if m.get('performanceDataStatus') is not None:
            self.performance_data_status = m.get('performanceDataStatus')
        if m.get('periodContractCount') is not None:
            self.period_contract_count = m.get('periodContractCount')
        self.related_contracts = []
        if m.get('relatedContracts') is not None:
            for k in m.get('relatedContracts'):
                temp_model = AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperationRelatedContracts()
                self.related_contracts.append(temp_model.from_map(k))
        if m.get('totalRelatedContractCount') is not None:
            self.total_related_contract_count = m.get('totalRelatedContractCount')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResultSubjectInfo(TeaModel):
    def __init__(
        self,
        credit_code: str = None,
        related_own_subjects: List[str] = None,
        subject_name: str = None,
        subject_tags: List[str] = None,
        unique_code: str = None,
    ):
        self.credit_code = credit_code
        self.related_own_subjects = related_own_subjects
        self.subject_name = subject_name
        self.subject_tags = subject_tags
        self.unique_code = unique_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.credit_code is not None:
            result['creditCode'] = self.credit_code
        if self.related_own_subjects is not None:
            result['relatedOwnSubjects'] = self.related_own_subjects
        if self.subject_name is not None:
            result['subjectName'] = self.subject_name
        if self.subject_tags is not None:
            result['subjectTags'] = self.subject_tags
        if self.unique_code is not None:
            result['uniqueCode'] = self.unique_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('creditCode') is not None:
            self.credit_code = m.get('creditCode')
        if m.get('relatedOwnSubjects') is not None:
            self.related_own_subjects = m.get('relatedOwnSubjects')
        if m.get('subjectName') is not None:
            self.subject_name = m.get('subjectName')
        if m.get('subjectTags') is not None:
            self.subject_tags = m.get('subjectTags')
        if m.get('uniqueCode') is not None:
            self.unique_code = m.get('uniqueCode')
        return self


class AnalyzeSubjectTransactionRiskResponseBodyResult(TeaModel):
    def __init__(
        self,
        ai_analysis: AnalyzeSubjectTransactionRiskResponseBodyResultAiAnalysis = None,
        current_contract: AnalyzeSubjectTransactionRiskResponseBodyResultCurrentContract = None,
        data_status: str = None,
        history_cooperation: AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperation = None,
        subject_info: AnalyzeSubjectTransactionRiskResponseBodyResultSubjectInfo = None,
    ):
        self.ai_analysis = ai_analysis
        self.current_contract = current_contract
        self.data_status = data_status
        self.history_cooperation = history_cooperation
        self.subject_info = subject_info

    def validate(self):
        if self.ai_analysis:
            self.ai_analysis.validate()
        if self.current_contract:
            self.current_contract.validate()
        if self.history_cooperation:
            self.history_cooperation.validate()
        if self.subject_info:
            self.subject_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.ai_analysis is not None:
            result['aiAnalysis'] = self.ai_analysis.to_map()
        if self.current_contract is not None:
            result['currentContract'] = self.current_contract.to_map()
        if self.data_status is not None:
            result['dataStatus'] = self.data_status
        if self.history_cooperation is not None:
            result['historyCooperation'] = self.history_cooperation.to_map()
        if self.subject_info is not None:
            result['subjectInfo'] = self.subject_info.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiAnalysis') is not None:
            temp_model = AnalyzeSubjectTransactionRiskResponseBodyResultAiAnalysis()
            self.ai_analysis = temp_model.from_map(m['aiAnalysis'])
        if m.get('currentContract') is not None:
            temp_model = AnalyzeSubjectTransactionRiskResponseBodyResultCurrentContract()
            self.current_contract = temp_model.from_map(m['currentContract'])
        if m.get('dataStatus') is not None:
            self.data_status = m.get('dataStatus')
        if m.get('historyCooperation') is not None:
            temp_model = AnalyzeSubjectTransactionRiskResponseBodyResultHistoryCooperation()
            self.history_cooperation = temp_model.from_map(m['historyCooperation'])
        if m.get('subjectInfo') is not None:
            temp_model = AnalyzeSubjectTransactionRiskResponseBodyResultSubjectInfo()
            self.subject_info = temp_model.from_map(m['subjectInfo'])
        return self


class AnalyzeSubjectTransactionRiskResponseBody(TeaModel):
    def __init__(
        self,
        result: AnalyzeSubjectTransactionRiskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = AnalyzeSubjectTransactionRiskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class AnalyzeSubjectTransactionRiskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: AnalyzeSubjectTransactionRiskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = AnalyzeSubjectTransactionRiskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class AsyncCreateContractAnalysisHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class AsyncCreateContractAnalysisRequestFileInfo(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_type: str = None,
        space_id: str = None,
        url: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_type = file_type
        self.space_id = space_id
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class AsyncCreateContractAnalysisRequest(TeaModel):
    def __init__(
        self,
        file_info: AsyncCreateContractAnalysisRequestFileInfo = None,
        originator_user_id: str = None,
    ):
        self.file_info = file_info
        self.originator_user_id = originator_user_id

    def validate(self):
        if self.file_info:
            self.file_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_info is not None:
            result['fileInfo'] = self.file_info.to_map()
        if self.originator_user_id is not None:
            result['originatorUserId'] = self.originator_user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileInfo') is not None:
            temp_model = AsyncCreateContractAnalysisRequestFileInfo()
            self.file_info = temp_model.from_map(m['fileInfo'])
        if m.get('originatorUserId') is not None:
            self.originator_user_id = m.get('originatorUserId')
        return self


class AsyncCreateContractAnalysisResponseBody(TeaModel):
    def __init__(
        self,
        result: bool = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class AsyncCreateContractAnalysisResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: AsyncCreateContractAnalysisResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = AsyncCreateContractAnalysisResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CancelContractReviewHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CancelContractReviewRequest(TeaModel):
    def __init__(
        self,
        review_type: str = None,
        task_id: str = None,
    ):
        self.review_type = review_type
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class CancelContractReviewResponseBody(TeaModel):
    def __init__(
        self,
        result: bool = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CancelContractReviewResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CancelContractReviewResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CancelContractReviewResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CancelReviewOrderHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CancelReviewOrderRequestEndFiles(TeaModel):
    def __init__(
        self,
        file_name: str = None,
        file_size: str = None,
        file_type: str = None,
        file_version: int = None,
        url: str = None,
    ):
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.file_version = file_version
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.file_version is not None:
            result['fileVersion'] = self.file_version
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('fileVersion') is not None:
            self.file_version = m.get('fileVersion')
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class CancelReviewOrderRequest(TeaModel):
    def __init__(
        self,
        end_files: List[CancelReviewOrderRequestEndFiles] = None,
        extension: str = None,
        order_id: str = None,
    ):
        self.end_files = end_files
        self.extension = extension
        self.order_id = order_id

    def validate(self):
        if self.end_files:
            for k in self.end_files:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['endFiles'] = []
        if self.end_files is not None:
            for k in self.end_files:
                result['endFiles'].append(k.to_map() if k else None)
        if self.extension is not None:
            result['extension'] = self.extension
        if self.order_id is not None:
            result['orderId'] = self.order_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.end_files = []
        if m.get('endFiles') is not None:
            for k in m.get('endFiles'):
                temp_model = CancelReviewOrderRequestEndFiles()
                self.end_files.append(temp_model.from_map(k))
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')
        return self


class CancelReviewOrderResponseBody(TeaModel):
    def __init__(
        self,
        result: str = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CancelReviewOrderResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CancelReviewOrderResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CancelReviewOrderResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CheckEsignFileHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CheckEsignFileRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        file_id: str = None,
        space_id: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.corp_id = corp_id
        # This parameter is required.
        self.file_id = file_id
        # This parameter is required.
        self.space_id = space_id
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class CheckEsignFileResponseBody(TeaModel):
    def __init__(
        self,
        result: bool = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CheckEsignFileResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CheckEsignFileResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CheckEsignFileResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ConfirmContractReviewHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class ConfirmContractReviewRequestCustomRulesItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class ConfirmContractReviewRequestCustomRules(TeaModel):
    def __init__(
        self,
        contract_type: str = None,
        description: str = None,
        id: str = None,
        items: List[ConfirmContractReviewRequestCustomRulesItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.contract_type = contract_type
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_type is not None:
            result['contract_type'] = self.contract_type
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contract_type') is not None:
            self.contract_type = m.get('contract_type')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = ConfirmContractReviewRequestCustomRulesItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class ConfirmContractReviewRequest(TeaModel):
    def __init__(
        self,
        action: str = None,
        checklist_id: str = None,
        contract_type: str = None,
        custom_rules: List[ConfirmContractReviewRequestCustomRules] = None,
        review_id: str = None,
        scale: str = None,
        session_id: str = None,
        standpoint: str = None,
    ):
        self.action = action
        self.checklist_id = checklist_id
        self.contract_type = contract_type
        self.custom_rules = custom_rules
        # This parameter is required.
        self.review_id = review_id
        self.scale = scale
        # This parameter is required.
        self.session_id = session_id
        self.standpoint = standpoint

    def validate(self):
        if self.custom_rules:
            for k in self.custom_rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.action is not None:
            result['action'] = self.action
        if self.checklist_id is not None:
            result['checklist_id'] = self.checklist_id
        if self.contract_type is not None:
            result['contract_type'] = self.contract_type
        result['custom_rules'] = []
        if self.custom_rules is not None:
            for k in self.custom_rules:
                result['custom_rules'].append(k.to_map() if k else None)
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.scale is not None:
            result['scale'] = self.scale
        if self.session_id is not None:
            result['session_id'] = self.session_id
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('checklist_id') is not None:
            self.checklist_id = m.get('checklist_id')
        if m.get('contract_type') is not None:
            self.contract_type = m.get('contract_type')
        self.custom_rules = []
        if m.get('custom_rules') is not None:
            for k in m.get('custom_rules'):
                temp_model = ConfirmContractReviewRequestCustomRules()
                self.custom_rules.append(temp_model.from_map(k))
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('scale') is not None:
            self.scale = m.get('scale')
        if m.get('session_id') is not None:
            self.session_id = m.get('session_id')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class ConfirmContractReviewShrinkRequest(TeaModel):
    def __init__(
        self,
        action: str = None,
        checklist_id: str = None,
        contract_type: str = None,
        custom_rules_shrink: str = None,
        review_id: str = None,
        scale: str = None,
        session_id: str = None,
        standpoint: str = None,
    ):
        self.action = action
        self.checklist_id = checklist_id
        self.contract_type = contract_type
        self.custom_rules_shrink = custom_rules_shrink
        # This parameter is required.
        self.review_id = review_id
        self.scale = scale
        # This parameter is required.
        self.session_id = session_id
        self.standpoint = standpoint

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.action is not None:
            result['action'] = self.action
        if self.checklist_id is not None:
            result['checklist_id'] = self.checklist_id
        if self.contract_type is not None:
            result['contract_type'] = self.contract_type
        if self.custom_rules_shrink is not None:
            result['custom_rules'] = self.custom_rules_shrink
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.scale is not None:
            result['scale'] = self.scale
        if self.session_id is not None:
            result['session_id'] = self.session_id
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('checklist_id') is not None:
            self.checklist_id = m.get('checklist_id')
        if m.get('contract_type') is not None:
            self.contract_type = m.get('contract_type')
        if m.get('custom_rules') is not None:
            self.custom_rules_shrink = m.get('custom_rules')
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('scale') is not None:
            self.scale = m.get('scale')
        if m.get('session_id') is not None:
            self.session_id = m.get('session_id')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class ConfirmContractReviewResponseBodyDataRecommended(TeaModel):
    def __init__(
        self,
        contract_type: str = None,
        scale: str = None,
        standpoint: str = None,
    ):
        self.contract_type = contract_type
        self.scale = scale
        self.standpoint = standpoint

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_type is not None:
            result['contract_type'] = self.contract_type
        if self.scale is not None:
            result['scale'] = self.scale
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contract_type') is not None:
            self.contract_type = m.get('contract_type')
        if m.get('scale') is not None:
            self.scale = m.get('scale')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class ConfirmContractReviewResponseBodyData(TeaModel):
    def __init__(
        self,
        recommended: ConfirmContractReviewResponseBodyDataRecommended = None,
        review_id: str = None,
        status: str = None,
    ):
        self.recommended = recommended
        self.review_id = review_id
        self.status = status

    def validate(self):
        if self.recommended:
            self.recommended.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.recommended is not None:
            result['recommended'] = self.recommended.to_map()
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recommended') is not None:
            temp_model = ConfirmContractReviewResponseBodyDataRecommended()
            self.recommended = temp_model.from_map(m['recommended'])
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('status') is not None:
            self.status = m.get('status')
        return self


class ConfirmContractReviewResponseBody(TeaModel):
    def __init__(
        self,
        data: ConfirmContractReviewResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = ConfirmContractReviewResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class ConfirmContractReviewResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ConfirmContractReviewResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = ConfirmContractReviewResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ContractAiReviewResultNotifyHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class ContractAiReviewResultNotifyRequestAnnotationsCommentTexts(TeaModel):
    def __init__(
        self,
        remark: str = None,
        risk_level: str = None,
        text: str = None,
    ):
        self.remark = remark
        self.risk_level = risk_level
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.remark is not None:
            result['remark'] = self.remark
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.text is not None:
            result['text'] = self.text
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('remark') is not None:
            self.remark = m.get('remark')
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('text') is not None:
            self.text = m.get('text')
        return self


class ContractAiReviewResultNotifyRequestAnnotations(TeaModel):
    def __init__(
        self,
        comment_texts: List[ContractAiReviewResultNotifyRequestAnnotationsCommentTexts] = None,
        id: int = None,
        original_text: str = None,
        paragraph: str = None,
        risk_level: str = None,
    ):
        self.comment_texts = comment_texts
        self.id = id
        self.original_text = original_text
        self.paragraph = paragraph
        self.risk_level = risk_level

    def validate(self):
        if self.comment_texts:
            for k in self.comment_texts:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['commentTexts'] = []
        if self.comment_texts is not None:
            for k in self.comment_texts:
                result['commentTexts'].append(k.to_map() if k else None)
        if self.id is not None:
            result['id'] = self.id
        if self.original_text is not None:
            result['originalText'] = self.original_text
        if self.paragraph is not None:
            result['paragraph'] = self.paragraph
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.comment_texts = []
        if m.get('commentTexts') is not None:
            for k in m.get('commentTexts'):
                temp_model = ContractAiReviewResultNotifyRequestAnnotationsCommentTexts()
                self.comment_texts.append(temp_model.from_map(k))
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('originalText') is not None:
            self.original_text = m.get('originalText')
        if m.get('paragraph') is not None:
            self.paragraph = m.get('paragraph')
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        return self


class ContractAiReviewResultNotifyRequest(TeaModel):
    def __init__(
        self,
        annotations: List[ContractAiReviewResultNotifyRequestAnnotations] = None,
        contract_ai_review_corp_id: str = None,
        contract_ai_review_id: int = None,
        error_code: str = None,
        error_msg: str = None,
        extension: str = None,
        success: bool = None,
    ):
        self.annotations = annotations
        # This parameter is required.
        self.contract_ai_review_corp_id = contract_ai_review_corp_id
        self.contract_ai_review_id = contract_ai_review_id
        self.error_code = error_code
        self.error_msg = error_msg
        self.extension = extension
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.annotations:
            for k in self.annotations:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['annotations'] = []
        if self.annotations is not None:
            for k in self.annotations:
                result['annotations'].append(k.to_map() if k else None)
        if self.contract_ai_review_corp_id is not None:
            result['contractAiReviewCorpId'] = self.contract_ai_review_corp_id
        if self.contract_ai_review_id is not None:
            result['contractAiReviewId'] = self.contract_ai_review_id
        if self.error_code is not None:
            result['errorCode'] = self.error_code
        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg
        if self.extension is not None:
            result['extension'] = self.extension
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.annotations = []
        if m.get('annotations') is not None:
            for k in m.get('annotations'):
                temp_model = ContractAiReviewResultNotifyRequestAnnotations()
                self.annotations.append(temp_model.from_map(k))
        if m.get('contractAiReviewCorpId') is not None:
            self.contract_ai_review_corp_id = m.get('contractAiReviewCorpId')
        if m.get('contractAiReviewId') is not None:
            self.contract_ai_review_id = m.get('contractAiReviewId')
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')
        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class ContractAiReviewResultNotifyResponseBody(TeaModel):
    def __init__(
        self,
        result: str = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class ContractAiReviewResultNotifyResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ContractAiReviewResultNotifyResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = ContractAiReviewResultNotifyResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ContractBenefitConsumeHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class ContractBenefitConsumeRequest(TeaModel):
    def __init__(
        self,
        benefit_point: str = None,
        biz_request_id: str = None,
        consume_quota: int = None,
        corp_id: str = None,
        ext_params: Dict[str, str] = None,
        isv_corp_id: str = None,
        opt_union_id: str = None,
    ):
        # This parameter is required.
        self.benefit_point = benefit_point
        # This parameter is required.
        self.biz_request_id = biz_request_id
        # This parameter is required.
        self.consume_quota = consume_quota
        # This parameter is required.
        self.corp_id = corp_id
        self.ext_params = ext_params
        # This parameter is required.
        self.isv_corp_id = isv_corp_id
        self.opt_union_id = opt_union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.benefit_point is not None:
            result['benefitPoint'] = self.benefit_point
        if self.biz_request_id is not None:
            result['bizRequestId'] = self.biz_request_id
        if self.consume_quota is not None:
            result['consumeQuota'] = self.consume_quota
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.ext_params is not None:
            result['extParams'] = self.ext_params
        if self.isv_corp_id is not None:
            result['isvCorpId'] = self.isv_corp_id
        if self.opt_union_id is not None:
            result['optUnionId'] = self.opt_union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('benefitPoint') is not None:
            self.benefit_point = m.get('benefitPoint')
        if m.get('bizRequestId') is not None:
            self.biz_request_id = m.get('bizRequestId')
        if m.get('consumeQuota') is not None:
            self.consume_quota = m.get('consumeQuota')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('extParams') is not None:
            self.ext_params = m.get('extParams')
        if m.get('isvCorpId') is not None:
            self.isv_corp_id = m.get('isvCorpId')
        if m.get('optUnionId') is not None:
            self.opt_union_id = m.get('optUnionId')
        return self


class ContractBenefitConsumeResponseBodyResult(TeaModel):
    def __init__(
        self,
        consume_result: bool = None,
    ):
        self.consume_result = consume_result

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.consume_result is not None:
            result['consumeResult'] = self.consume_result
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('consumeResult') is not None:
            self.consume_result = m.get('consumeResult')
        return self


class ContractBenefitConsumeResponseBody(TeaModel):
    def __init__(
        self,
        result: ContractBenefitConsumeResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = ContractBenefitConsumeResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class ContractBenefitConsumeResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ContractBenefitConsumeResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = ContractBenefitConsumeResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateChecklistRuleHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateChecklistRuleRequestItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class CreateChecklistRuleRequest(TeaModel):
    def __init__(
        self,
        contract_type: str = None,
        corp_id: str = None,
        description: str = None,
        items: List[CreateChecklistRuleRequestItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.contract_type = contract_type
        self.corp_id = corp_id
        self.description = description
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_type is not None:
            result['contract_type'] = self.contract_type
        if self.corp_id is not None:
            result['corp_id'] = self.corp_id
        if self.description is not None:
            result['description'] = self.description
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contract_type') is not None:
            self.contract_type = m.get('contract_type')
        if m.get('corp_id') is not None:
            self.corp_id = m.get('corp_id')
        if m.get('description') is not None:
            self.description = m.get('description')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = CreateChecklistRuleRequestItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class CreateChecklistRuleShrinkRequest(TeaModel):
    def __init__(
        self,
        contract_type: str = None,
        corp_id: str = None,
        description: str = None,
        items_shrink: str = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.contract_type = contract_type
        self.corp_id = corp_id
        self.description = description
        self.items_shrink = items_shrink
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_type is not None:
            result['contract_type'] = self.contract_type
        if self.corp_id is not None:
            result['corp_id'] = self.corp_id
        if self.description is not None:
            result['description'] = self.description
        if self.items_shrink is not None:
            result['items'] = self.items_shrink
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contract_type') is not None:
            self.contract_type = m.get('contract_type')
        if m.get('corp_id') is not None:
            self.corp_id = m.get('corp_id')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('items') is not None:
            self.items_shrink = m.get('items')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class CreateChecklistRuleResponseBodyDataRuleItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class CreateChecklistRuleResponseBodyDataRule(TeaModel):
    def __init__(
        self,
        custom: bool = None,
        description: str = None,
        id: str = None,
        items: List[CreateChecklistRuleResponseBodyDataRuleItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.custom = custom
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.custom is not None:
            result['custom'] = self.custom
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = CreateChecklistRuleResponseBodyDataRuleItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class CreateChecklistRuleResponseBodyData(TeaModel):
    def __init__(
        self,
        rule: CreateChecklistRuleResponseBodyDataRule = None,
    ):
        self.rule = rule

    def validate(self):
        if self.rule:
            self.rule.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.rule is not None:
            result['rule'] = self.rule.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('rule') is not None:
            temp_model = CreateChecklistRuleResponseBodyDataRule()
            self.rule = temp_model.from_map(m['rule'])
        return self


class CreateChecklistRuleResponseBody(TeaModel):
    def __init__(
        self,
        data: CreateChecklistRuleResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateChecklistRuleResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class CreateChecklistRuleResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateChecklistRuleResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateChecklistRuleResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateContractAppsCompareTaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateContractAppsCompareTaskRequestComparativeFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractAppsCompareTaskRequestStandardFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractAppsCompareTaskRequest(TeaModel):
    def __init__(
        self,
        comparative_file: CreateContractAppsCompareTaskRequestComparativeFile = None,
        comparative_file_download_url: str = None,
        comparative_file_name: str = None,
        file_source: str = None,
        request_id: str = None,
        standard_file: CreateContractAppsCompareTaskRequestStandardFile = None,
        standard_file_download_url: str = None,
        standard_file_name: str = None,
        union_id: str = None,
    ):
        self.comparative_file = comparative_file
        self.comparative_file_download_url = comparative_file_download_url
        # This parameter is required.
        self.comparative_file_name = comparative_file_name
        # This parameter is required.
        self.file_source = file_source
        # This parameter is required.
        self.request_id = request_id
        self.standard_file = standard_file
        self.standard_file_download_url = standard_file_download_url
        # This parameter is required.
        self.standard_file_name = standard_file_name
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        if self.comparative_file:
            self.comparative_file.validate()
        if self.standard_file:
            self.standard_file.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.comparative_file is not None:
            result['comparativeFile'] = self.comparative_file.to_map()
        if self.comparative_file_download_url is not None:
            result['comparativeFileDownloadUrl'] = self.comparative_file_download_url
        if self.comparative_file_name is not None:
            result['comparativeFileName'] = self.comparative_file_name
        if self.file_source is not None:
            result['fileSource'] = self.file_source
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.standard_file is not None:
            result['standardFile'] = self.standard_file.to_map()
        if self.standard_file_download_url is not None:
            result['standardFileDownloadUrl'] = self.standard_file_download_url
        if self.standard_file_name is not None:
            result['standardFileName'] = self.standard_file_name
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comparativeFile') is not None:
            temp_model = CreateContractAppsCompareTaskRequestComparativeFile()
            self.comparative_file = temp_model.from_map(m['comparativeFile'])
        if m.get('comparativeFileDownloadUrl') is not None:
            self.comparative_file_download_url = m.get('comparativeFileDownloadUrl')
        if m.get('comparativeFileName') is not None:
            self.comparative_file_name = m.get('comparativeFileName')
        if m.get('fileSource') is not None:
            self.file_source = m.get('fileSource')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('standardFile') is not None:
            temp_model = CreateContractAppsCompareTaskRequestStandardFile()
            self.standard_file = temp_model.from_map(m['standardFile'])
        if m.get('standardFileDownloadUrl') is not None:
            self.standard_file_download_url = m.get('standardFileDownloadUrl')
        if m.get('standardFileName') is not None:
            self.standard_file_name = m.get('standardFileName')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class CreateContractAppsCompareTaskResponseBodyResultData(TeaModel):
    def __init__(
        self,
        compare_task_id: str = None,
    ):
        self.compare_task_id = compare_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.compare_task_id is not None:
            result['compareTaskId'] = self.compare_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compareTaskId') is not None:
            self.compare_task_id = m.get('compareTaskId')
        return self


class CreateContractAppsCompareTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateContractAppsCompareTaskResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateContractAppsCompareTaskResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateContractAppsCompareTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateContractAppsCompareTaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateContractAppsCompareTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateContractAppsCompareTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateContractAppsCompareTaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateContractAppsCompareTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateContractAppsExtractTaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateContractAppsExtractTaskRequestContractFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractAppsExtractTaskRequest(TeaModel):
    def __init__(
        self,
        contract_file: CreateContractAppsExtractTaskRequestContractFile = None,
        contract_file_download_url: str = None,
        contract_file_name: str = None,
        extract_keys: List[str] = None,
        file_source: str = None,
        request_id: str = None,
        union_id: str = None,
    ):
        self.contract_file = contract_file
        self.contract_file_download_url = contract_file_download_url
        # This parameter is required.
        self.contract_file_name = contract_file_name
        # This parameter is required.
        self.extract_keys = extract_keys
        # This parameter is required.
        self.file_source = file_source
        # This parameter is required.
        self.request_id = request_id
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        if self.contract_file:
            self.contract_file.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_file is not None:
            result['contractFile'] = self.contract_file.to_map()
        if self.contract_file_download_url is not None:
            result['contractFileDownloadUrl'] = self.contract_file_download_url
        if self.contract_file_name is not None:
            result['contractFileName'] = self.contract_file_name
        if self.extract_keys is not None:
            result['extractKeys'] = self.extract_keys
        if self.file_source is not None:
            result['fileSource'] = self.file_source
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractFile') is not None:
            temp_model = CreateContractAppsExtractTaskRequestContractFile()
            self.contract_file = temp_model.from_map(m['contractFile'])
        if m.get('contractFileDownloadUrl') is not None:
            self.contract_file_download_url = m.get('contractFileDownloadUrl')
        if m.get('contractFileName') is not None:
            self.contract_file_name = m.get('contractFileName')
        if m.get('extractKeys') is not None:
            self.extract_keys = m.get('extractKeys')
        if m.get('fileSource') is not None:
            self.file_source = m.get('fileSource')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class CreateContractAppsExtractTaskResponseBodyResultData(TeaModel):
    def __init__(
        self,
        extract_task_id: str = None,
    ):
        self.extract_task_id = extract_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.extract_task_id is not None:
            result['extractTaskId'] = self.extract_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extractTaskId') is not None:
            self.extract_task_id = m.get('extractTaskId')
        return self


class CreateContractAppsExtractTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateContractAppsExtractTaskResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateContractAppsExtractTaskResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateContractAppsExtractTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateContractAppsExtractTaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateContractAppsExtractTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateContractAppsExtractTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateContractAppsExtractTaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateContractAppsExtractTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateContractAppsReviewTaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateContractAppsReviewTaskRequestContractFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractAppsReviewTaskRequestReviewCustomRules(TeaModel):
    def __init__(
        self,
        risk_level: str = None,
        rule_desc: str = None,
        rule_sequence: str = None,
        rule_tag: str = None,
        rule_title: str = None,
    ):
        self.risk_level = risk_level
        self.rule_desc = rule_desc
        self.rule_sequence = rule_sequence
        self.rule_tag = rule_tag
        self.rule_title = rule_title

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.rule_desc is not None:
            result['ruleDesc'] = self.rule_desc
        if self.rule_sequence is not None:
            result['ruleSequence'] = self.rule_sequence
        if self.rule_tag is not None:
            result['ruleTag'] = self.rule_tag
        if self.rule_title is not None:
            result['ruleTitle'] = self.rule_title
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('ruleDesc') is not None:
            self.rule_desc = m.get('ruleDesc')
        if m.get('ruleSequence') is not None:
            self.rule_sequence = m.get('ruleSequence')
        if m.get('ruleTag') is not None:
            self.rule_tag = m.get('ruleTag')
        if m.get('ruleTitle') is not None:
            self.rule_title = m.get('ruleTitle')
        return self


class CreateContractAppsReviewTaskRequest(TeaModel):
    def __init__(
        self,
        contract_file: CreateContractAppsReviewTaskRequestContractFile = None,
        contract_file_download_url: str = None,
        contract_file_name: str = None,
        file_source: str = None,
        request_id: str = None,
        review_custom_rules: List[CreateContractAppsReviewTaskRequestReviewCustomRules] = None,
        rule_type: str = None,
        standpoint: str = None,
        union_id: str = None,
    ):
        self.contract_file = contract_file
        self.contract_file_download_url = contract_file_download_url
        # This parameter is required.
        self.contract_file_name = contract_file_name
        # This parameter is required.
        self.file_source = file_source
        # This parameter is required.
        self.request_id = request_id
        self.review_custom_rules = review_custom_rules
        self.rule_type = rule_type
        self.standpoint = standpoint
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        if self.contract_file:
            self.contract_file.validate()
        if self.review_custom_rules:
            for k in self.review_custom_rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_file is not None:
            result['contractFile'] = self.contract_file.to_map()
        if self.contract_file_download_url is not None:
            result['contractFileDownloadUrl'] = self.contract_file_download_url
        if self.contract_file_name is not None:
            result['contractFileName'] = self.contract_file_name
        if self.file_source is not None:
            result['fileSource'] = self.file_source
        if self.request_id is not None:
            result['requestId'] = self.request_id
        result['reviewCustomRules'] = []
        if self.review_custom_rules is not None:
            for k in self.review_custom_rules:
                result['reviewCustomRules'].append(k.to_map() if k else None)
        if self.rule_type is not None:
            result['ruleType'] = self.rule_type
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractFile') is not None:
            temp_model = CreateContractAppsReviewTaskRequestContractFile()
            self.contract_file = temp_model.from_map(m['contractFile'])
        if m.get('contractFileDownloadUrl') is not None:
            self.contract_file_download_url = m.get('contractFileDownloadUrl')
        if m.get('contractFileName') is not None:
            self.contract_file_name = m.get('contractFileName')
        if m.get('fileSource') is not None:
            self.file_source = m.get('fileSource')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        self.review_custom_rules = []
        if m.get('reviewCustomRules') is not None:
            for k in m.get('reviewCustomRules'):
                temp_model = CreateContractAppsReviewTaskRequestReviewCustomRules()
                self.review_custom_rules.append(temp_model.from_map(k))
        if m.get('ruleType') is not None:
            self.rule_type = m.get('ruleType')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class CreateContractAppsReviewTaskResponseBodyResultData(TeaModel):
    def __init__(
        self,
        review_task_id: str = None,
    ):
        self.review_task_id = review_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_task_id is not None:
            result['reviewTaskId'] = self.review_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('reviewTaskId') is not None:
            self.review_task_id = m.get('reviewTaskId')
        return self


class CreateContractAppsReviewTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateContractAppsReviewTaskResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateContractAppsReviewTaskResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateContractAppsReviewTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateContractAppsReviewTaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateContractAppsReviewTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateContractAppsReviewTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateContractAppsReviewTaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateContractAppsReviewTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateContractAppsTermsExtractEaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateContractAppsTermsExtractEaskRequestContractFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractAppsTermsExtractEaskRequestExtractRulesTermRules(TeaModel):
    def __init__(
        self,
        description: str = None,
        term_category: str = None,
    ):
        self.description = description
        self.term_category = term_category

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.description is not None:
            result['description'] = self.description
        if self.term_category is not None:
            result['termCategory'] = self.term_category
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('termCategory') is not None:
            self.term_category = m.get('termCategory')
        return self


class CreateContractAppsTermsExtractEaskRequestExtractRules(TeaModel):
    def __init__(
        self,
        rule_category: str = None,
        term_rules: List[CreateContractAppsTermsExtractEaskRequestExtractRulesTermRules] = None,
    ):
        self.rule_category = rule_category
        self.term_rules = term_rules

    def validate(self):
        if self.term_rules:
            for k in self.term_rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.rule_category is not None:
            result['ruleCategory'] = self.rule_category
        result['termRules'] = []
        if self.term_rules is not None:
            for k in self.term_rules:
                result['termRules'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ruleCategory') is not None:
            self.rule_category = m.get('ruleCategory')
        self.term_rules = []
        if m.get('termRules') is not None:
            for k in m.get('termRules'):
                temp_model = CreateContractAppsTermsExtractEaskRequestExtractRulesTermRules()
                self.term_rules.append(temp_model.from_map(k))
        return self


class CreateContractAppsTermsExtractEaskRequest(TeaModel):
    def __init__(
        self,
        contract_file: CreateContractAppsTermsExtractEaskRequestContractFile = None,
        contract_file_download_url: str = None,
        contract_file_name: str = None,
        extract_rules: List[CreateContractAppsTermsExtractEaskRequestExtractRules] = None,
        file_source: str = None,
        request_id: str = None,
        union_id: str = None,
    ):
        self.contract_file = contract_file
        self.contract_file_download_url = contract_file_download_url
        self.contract_file_name = contract_file_name
        self.extract_rules = extract_rules
        self.file_source = file_source
        self.request_id = request_id
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        if self.contract_file:
            self.contract_file.validate()
        if self.extract_rules:
            for k in self.extract_rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_file is not None:
            result['contractFile'] = self.contract_file.to_map()
        if self.contract_file_download_url is not None:
            result['contractFileDownloadUrl'] = self.contract_file_download_url
        if self.contract_file_name is not None:
            result['contractFileName'] = self.contract_file_name
        result['extractRules'] = []
        if self.extract_rules is not None:
            for k in self.extract_rules:
                result['extractRules'].append(k.to_map() if k else None)
        if self.file_source is not None:
            result['fileSource'] = self.file_source
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractFile') is not None:
            temp_model = CreateContractAppsTermsExtractEaskRequestContractFile()
            self.contract_file = temp_model.from_map(m['contractFile'])
        if m.get('contractFileDownloadUrl') is not None:
            self.contract_file_download_url = m.get('contractFileDownloadUrl')
        if m.get('contractFileName') is not None:
            self.contract_file_name = m.get('contractFileName')
        self.extract_rules = []
        if m.get('extractRules') is not None:
            for k in m.get('extractRules'):
                temp_model = CreateContractAppsTermsExtractEaskRequestExtractRules()
                self.extract_rules.append(temp_model.from_map(k))
        if m.get('fileSource') is not None:
            self.file_source = m.get('fileSource')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class CreateContractAppsTermsExtractEaskResponseBodyResultData(TeaModel):
    def __init__(
        self,
        extract_task_id: str = None,
    ):
        self.extract_task_id = extract_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.extract_task_id is not None:
            result['extractTaskId'] = self.extract_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extractTaskId') is not None:
            self.extract_task_id = m.get('extractTaskId')
        return self


class CreateContractAppsTermsExtractEaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateContractAppsTermsExtractEaskResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateContractAppsTermsExtractEaskResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateContractAppsTermsExtractEaskResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateContractAppsTermsExtractEaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateContractAppsTermsExtractEaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateContractAppsTermsExtractEaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateContractAppsTermsExtractEaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateContractAppsTermsExtractEaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateContractCompareTaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateContractCompareTaskRequestComparativeFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractCompareTaskRequestStandardFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractCompareTaskRequest(TeaModel):
    def __init__(
        self,
        comparative_file: CreateContractCompareTaskRequestComparativeFile = None,
        comparative_file_download_url: str = None,
        comparative_file_name: str = None,
        file_source: str = None,
        request_id: str = None,
        standard_file: CreateContractCompareTaskRequestStandardFile = None,
        standard_file_download_url: str = None,
        standard_file_name: str = None,
    ):
        self.comparative_file = comparative_file
        self.comparative_file_download_url = comparative_file_download_url
        # This parameter is required.
        self.comparative_file_name = comparative_file_name
        # This parameter is required.
        self.file_source = file_source
        # This parameter is required.
        self.request_id = request_id
        self.standard_file = standard_file
        self.standard_file_download_url = standard_file_download_url
        # This parameter is required.
        self.standard_file_name = standard_file_name

    def validate(self):
        if self.comparative_file:
            self.comparative_file.validate()
        if self.standard_file:
            self.standard_file.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.comparative_file is not None:
            result['comparativeFile'] = self.comparative_file.to_map()
        if self.comparative_file_download_url is not None:
            result['comparativeFileDownloadUrl'] = self.comparative_file_download_url
        if self.comparative_file_name is not None:
            result['comparativeFileName'] = self.comparative_file_name
        if self.file_source is not None:
            result['fileSource'] = self.file_source
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.standard_file is not None:
            result['standardFile'] = self.standard_file.to_map()
        if self.standard_file_download_url is not None:
            result['standardFileDownloadUrl'] = self.standard_file_download_url
        if self.standard_file_name is not None:
            result['standardFileName'] = self.standard_file_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comparativeFile') is not None:
            temp_model = CreateContractCompareTaskRequestComparativeFile()
            self.comparative_file = temp_model.from_map(m['comparativeFile'])
        if m.get('comparativeFileDownloadUrl') is not None:
            self.comparative_file_download_url = m.get('comparativeFileDownloadUrl')
        if m.get('comparativeFileName') is not None:
            self.comparative_file_name = m.get('comparativeFileName')
        if m.get('fileSource') is not None:
            self.file_source = m.get('fileSource')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('standardFile') is not None:
            temp_model = CreateContractCompareTaskRequestStandardFile()
            self.standard_file = temp_model.from_map(m['standardFile'])
        if m.get('standardFileDownloadUrl') is not None:
            self.standard_file_download_url = m.get('standardFileDownloadUrl')
        if m.get('standardFileName') is not None:
            self.standard_file_name = m.get('standardFileName')
        return self


class CreateContractCompareTaskResponseBodyResultData(TeaModel):
    def __init__(
        self,
        compare_task_id: str = None,
    ):
        self.compare_task_id = compare_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.compare_task_id is not None:
            result['compareTaskId'] = self.compare_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compareTaskId') is not None:
            self.compare_task_id = m.get('compareTaskId')
        return self


class CreateContractCompareTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateContractCompareTaskResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateContractCompareTaskResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateContractCompareTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateContractCompareTaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateContractCompareTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateContractCompareTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateContractCompareTaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateContractCompareTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateContractExtractTaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateContractExtractTaskRequestContractFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractExtractTaskRequest(TeaModel):
    def __init__(
        self,
        contract_file: CreateContractExtractTaskRequestContractFile = None,
        contract_file_download_url: str = None,
        contract_file_name: str = None,
        extract_keys: List[str] = None,
        file_source: str = None,
        request_id: str = None,
    ):
        self.contract_file = contract_file
        self.contract_file_download_url = contract_file_download_url
        # This parameter is required.
        self.contract_file_name = contract_file_name
        # This parameter is required.
        self.extract_keys = extract_keys
        # This parameter is required.
        self.file_source = file_source
        # This parameter is required.
        self.request_id = request_id

    def validate(self):
        if self.contract_file:
            self.contract_file.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_file is not None:
            result['contractFile'] = self.contract_file.to_map()
        if self.contract_file_download_url is not None:
            result['contractFileDownloadUrl'] = self.contract_file_download_url
        if self.contract_file_name is not None:
            result['contractFileName'] = self.contract_file_name
        if self.extract_keys is not None:
            result['extractKeys'] = self.extract_keys
        if self.file_source is not None:
            result['fileSource'] = self.file_source
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractFile') is not None:
            temp_model = CreateContractExtractTaskRequestContractFile()
            self.contract_file = temp_model.from_map(m['contractFile'])
        if m.get('contractFileDownloadUrl') is not None:
            self.contract_file_download_url = m.get('contractFileDownloadUrl')
        if m.get('contractFileName') is not None:
            self.contract_file_name = m.get('contractFileName')
        if m.get('extractKeys') is not None:
            self.extract_keys = m.get('extractKeys')
        if m.get('fileSource') is not None:
            self.file_source = m.get('fileSource')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateContractExtractTaskResponseBodyResultData(TeaModel):
    def __init__(
        self,
        extract_task_id: str = None,
    ):
        self.extract_task_id = extract_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.extract_task_id is not None:
            result['extractTaskId'] = self.extract_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extractTaskId') is not None:
            self.extract_task_id = m.get('extractTaskId')
        return self


class CreateContractExtractTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateContractExtractTaskResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateContractExtractTaskResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateContractExtractTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateContractExtractTaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateContractExtractTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateContractExtractTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateContractExtractTaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateContractExtractTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateContractReviewHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateContractReviewRequestFileInfo(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: str = None,
        file_type: str = None,
        space_id: str = None,
        url: str = None,
    ):
        # This parameter is required.
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        # This parameter is required.
        self.space_id = space_id
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class CreateContractReviewRequest(TeaModel):
    def __init__(
        self,
        company_list: List[str] = None,
        custom_review_rules: str = None,
        file_info: CreateContractReviewRequestFileInfo = None,
        originator_user_id: str = None,
        review_position: str = None,
        review_result_type: str = None,
        review_type: str = None,
    ):
        self.company_list = company_list
        self.custom_review_rules = custom_review_rules
        self.file_info = file_info
        self.originator_user_id = originator_user_id
        self.review_position = review_position
        self.review_result_type = review_result_type
        self.review_type = review_type

    def validate(self):
        if self.file_info:
            self.file_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_list is not None:
            result['companyList'] = self.company_list
        if self.custom_review_rules is not None:
            result['customReviewRules'] = self.custom_review_rules
        if self.file_info is not None:
            result['fileInfo'] = self.file_info.to_map()
        if self.originator_user_id is not None:
            result['originatorUserId'] = self.originator_user_id
        if self.review_position is not None:
            result['reviewPosition'] = self.review_position
        if self.review_result_type is not None:
            result['reviewResultType'] = self.review_result_type
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyList') is not None:
            self.company_list = m.get('companyList')
        if m.get('customReviewRules') is not None:
            self.custom_review_rules = m.get('customReviewRules')
        if m.get('fileInfo') is not None:
            temp_model = CreateContractReviewRequestFileInfo()
            self.file_info = temp_model.from_map(m['fileInfo'])
        if m.get('originatorUserId') is not None:
            self.originator_user_id = m.get('originatorUserId')
        if m.get('reviewPosition') is not None:
            self.review_position = m.get('reviewPosition')
        if m.get('reviewResultType') is not None:
            self.review_result_type = m.get('reviewResultType')
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        return self


class CreateContractReviewResponseBodyResult(TeaModel):
    def __init__(
        self,
        plan_finish_time: int = None,
        review_type: str = None,
        task_id: str = None,
    ):
        self.plan_finish_time = plan_finish_time
        self.review_type = review_type
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.plan_finish_time is not None:
            result['planFinishTime'] = self.plan_finish_time
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('planFinishTime') is not None:
            self.plan_finish_time = m.get('planFinishTime')
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class CreateContractReviewResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateContractReviewResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateContractReviewResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateContractReviewResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateContractReviewResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateContractReviewResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateContractReviewTaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateContractReviewTaskRequestContractFile(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateContractReviewTaskRequestReviewCustomRules(TeaModel):
    def __init__(
        self,
        risk_level: str = None,
        rule_desc: str = None,
        rule_sequence: str = None,
        rule_tag: str = None,
        rule_title: str = None,
    ):
        self.risk_level = risk_level
        self.rule_desc = rule_desc
        self.rule_sequence = rule_sequence
        self.rule_tag = rule_tag
        self.rule_title = rule_title

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.rule_desc is not None:
            result['ruleDesc'] = self.rule_desc
        if self.rule_sequence is not None:
            result['ruleSequence'] = self.rule_sequence
        if self.rule_tag is not None:
            result['ruleTag'] = self.rule_tag
        if self.rule_title is not None:
            result['ruleTitle'] = self.rule_title
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('ruleDesc') is not None:
            self.rule_desc = m.get('ruleDesc')
        if m.get('ruleSequence') is not None:
            self.rule_sequence = m.get('ruleSequence')
        if m.get('ruleTag') is not None:
            self.rule_tag = m.get('ruleTag')
        if m.get('ruleTitle') is not None:
            self.rule_title = m.get('ruleTitle')
        return self


class CreateContractReviewTaskRequest(TeaModel):
    def __init__(
        self,
        contract_file: CreateContractReviewTaskRequestContractFile = None,
        contract_file_download_url: str = None,
        contract_file_name: str = None,
        file_source: str = None,
        request_id: str = None,
        review_custom_rules: List[CreateContractReviewTaskRequestReviewCustomRules] = None,
        rule_type: str = None,
        standpoint: str = None,
    ):
        self.contract_file = contract_file
        self.contract_file_download_url = contract_file_download_url
        # This parameter is required.
        self.contract_file_name = contract_file_name
        # This parameter is required.
        self.file_source = file_source
        # This parameter is required.
        self.request_id = request_id
        self.review_custom_rules = review_custom_rules
        self.rule_type = rule_type
        self.standpoint = standpoint

    def validate(self):
        if self.contract_file:
            self.contract_file.validate()
        if self.review_custom_rules:
            for k in self.review_custom_rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_file is not None:
            result['contractFile'] = self.contract_file.to_map()
        if self.contract_file_download_url is not None:
            result['contractFileDownloadUrl'] = self.contract_file_download_url
        if self.contract_file_name is not None:
            result['contractFileName'] = self.contract_file_name
        if self.file_source is not None:
            result['fileSource'] = self.file_source
        if self.request_id is not None:
            result['requestId'] = self.request_id
        result['reviewCustomRules'] = []
        if self.review_custom_rules is not None:
            for k in self.review_custom_rules:
                result['reviewCustomRules'].append(k.to_map() if k else None)
        if self.rule_type is not None:
            result['ruleType'] = self.rule_type
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractFile') is not None:
            temp_model = CreateContractReviewTaskRequestContractFile()
            self.contract_file = temp_model.from_map(m['contractFile'])
        if m.get('contractFileDownloadUrl') is not None:
            self.contract_file_download_url = m.get('contractFileDownloadUrl')
        if m.get('contractFileName') is not None:
            self.contract_file_name = m.get('contractFileName')
        if m.get('fileSource') is not None:
            self.file_source = m.get('fileSource')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        self.review_custom_rules = []
        if m.get('reviewCustomRules') is not None:
            for k in m.get('reviewCustomRules'):
                temp_model = CreateContractReviewTaskRequestReviewCustomRules()
                self.review_custom_rules.append(temp_model.from_map(k))
        if m.get('ruleType') is not None:
            self.rule_type = m.get('ruleType')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class CreateContractReviewTaskResponseBodyResultData(TeaModel):
    def __init__(
        self,
        review_task_id: str = None,
    ):
        self.review_task_id = review_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_task_id is not None:
            result['reviewTaskId'] = self.review_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('reviewTaskId') is not None:
            self.review_task_id = m.get('reviewTaskId')
        return self


class CreateContractReviewTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateContractReviewTaskResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateContractReviewTaskResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateContractReviewTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateContractReviewTaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateContractReviewTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateContractReviewTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateContractReviewTaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateContractReviewTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateReviewChecklistHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateReviewChecklistRequestRulesItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class CreateReviewChecklistRequestRules(TeaModel):
    def __init__(
        self,
        custom: bool = None,
        description: str = None,
        id: str = None,
        items: List[CreateReviewChecklistRequestRulesItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.custom = custom
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.custom is not None:
            result['custom'] = self.custom
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = CreateReviewChecklistRequestRulesItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class CreateReviewChecklistRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        name: str = None,
        rules: List[CreateReviewChecklistRequestRules] = None,
    ):
        self.corp_id = corp_id
        self.name = name
        self.rules = rules

    def validate(self):
        if self.rules:
            for k in self.rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corp_id'] = self.corp_id
        if self.name is not None:
            result['name'] = self.name
        result['rules'] = []
        if self.rules is not None:
            for k in self.rules:
                result['rules'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corp_id') is not None:
            self.corp_id = m.get('corp_id')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.rules = []
        if m.get('rules') is not None:
            for k in m.get('rules'):
                temp_model = CreateReviewChecklistRequestRules()
                self.rules.append(temp_model.from_map(k))
        return self


class CreateReviewChecklistShrinkRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        name: str = None,
        rules_shrink: str = None,
    ):
        self.corp_id = corp_id
        self.name = name
        self.rules_shrink = rules_shrink

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corp_id'] = self.corp_id
        if self.name is not None:
            result['name'] = self.name
        if self.rules_shrink is not None:
            result['rules'] = self.rules_shrink
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corp_id') is not None:
            self.corp_id = m.get('corp_id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('rules') is not None:
            self.rules_shrink = m.get('rules')
        return self


class CreateReviewChecklistResponseBodyDataChecklistRulesItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class CreateReviewChecklistResponseBodyDataChecklistRules(TeaModel):
    def __init__(
        self,
        custom: bool = None,
        description: str = None,
        id: str = None,
        items: List[CreateReviewChecklistResponseBodyDataChecklistRulesItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.custom = custom
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.custom is not None:
            result['custom'] = self.custom
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = CreateReviewChecklistResponseBodyDataChecklistRulesItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class CreateReviewChecklistResponseBodyDataChecklist(TeaModel):
    def __init__(
        self,
        created_at: str = None,
        id: str = None,
        name: str = None,
        rules: List[CreateReviewChecklistResponseBodyDataChecklistRules] = None,
        updated_at: str = None,
        version: int = None,
    ):
        self.created_at = created_at
        self.id = id
        self.name = name
        self.rules = rules
        self.updated_at = updated_at
        self.version = version

    def validate(self):
        if self.rules:
            for k in self.rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.created_at is not None:
            result['created_at'] = self.created_at
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        result['rules'] = []
        if self.rules is not None:
            for k in self.rules:
                result['rules'].append(k.to_map() if k else None)
        if self.updated_at is not None:
            result['updated_at'] = self.updated_at
        if self.version is not None:
            result['version'] = self.version
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('created_at') is not None:
            self.created_at = m.get('created_at')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.rules = []
        if m.get('rules') is not None:
            for k in m.get('rules'):
                temp_model = CreateReviewChecklistResponseBodyDataChecklistRules()
                self.rules.append(temp_model.from_map(k))
        if m.get('updated_at') is not None:
            self.updated_at = m.get('updated_at')
        if m.get('version') is not None:
            self.version = m.get('version')
        return self


class CreateReviewChecklistResponseBodyData(TeaModel):
    def __init__(
        self,
        checklist: CreateReviewChecklistResponseBodyDataChecklist = None,
    ):
        self.checklist = checklist

    def validate(self):
        if self.checklist:
            self.checklist.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.checklist is not None:
            result['checklist'] = self.checklist.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('checklist') is not None:
            temp_model = CreateReviewChecklistResponseBodyDataChecklist()
            self.checklist = temp_model.from_map(m['checklist'])
        return self


class CreateReviewChecklistResponseBody(TeaModel):
    def __init__(
        self,
        data: CreateReviewChecklistResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateReviewChecklistResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class CreateReviewChecklistResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateReviewChecklistResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateReviewChecklistResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateSignFlowHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateSignFlowRequestSignDocs(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: int = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class CreateSignFlowRequestSignFlowConfig(TeaModel):
    def __init__(
        self,
        auto_start: bool = None,
        is_ordered_sign: bool = None,
        sign_flow_name: str = None,
    ):
        self.auto_start = auto_start
        self.is_ordered_sign = is_ordered_sign
        self.sign_flow_name = sign_flow_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.auto_start is not None:
            result['autoStart'] = self.auto_start
        if self.is_ordered_sign is not None:
            result['isOrderedSign'] = self.is_ordered_sign
        if self.sign_flow_name is not None:
            result['signFlowName'] = self.sign_flow_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('autoStart') is not None:
            self.auto_start = m.get('autoStart')
        if m.get('isOrderedSign') is not None:
            self.is_ordered_sign = m.get('isOrderedSign')
        if m.get('signFlowName') is not None:
            self.sign_flow_name = m.get('signFlowName')
        return self


class CreateSignFlowRequestSignFlowInitiator(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
        user_id: str = None,
    ):
        self.company_id = company_id
        self.org_name = org_name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class CreateSignFlowRequestSignersOrgInfo(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
    ):
        self.company_id = company_id
        self.org_name = org_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        return self


class CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfigSignDateConfig(TeaModel):
    def __init__(
        self,
        date_format: str = None,
        show_sign_date: bool = None,
    ):
        self.date_format = date_format
        self.show_sign_date = show_sign_date

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.date_format is not None:
            result['dateFormat'] = self.date_format
        if self.show_sign_date is not None:
            result['showSignDate'] = self.show_sign_date
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dateFormat') is not None:
            self.date_format = m.get('dateFormat')
        if m.get('showSignDate') is not None:
            self.show_sign_date = m.get('showSignDate')
        return self


class CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfigSignPositionConfig(TeaModel):
    def __init__(
        self,
        position_page: int = None,
        position_x: float = None,
        position_y: float = None,
    ):
        self.position_page = position_page
        self.position_x = position_x
        self.position_y = position_y

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.position_page is not None:
            result['positionPage'] = self.position_page
        if self.position_x is not None:
            result['positionX'] = self.position_x
        if self.position_y is not None:
            result['positionY'] = self.position_y
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('positionPage') is not None:
            self.position_page = m.get('positionPage')
        if m.get('positionX') is not None:
            self.position_x = m.get('positionX')
        if m.get('positionY') is not None:
            self.position_y = m.get('positionY')
        return self


class CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfig(TeaModel):
    def __init__(
        self,
        available_org_seal_types: List[str] = None,
        available_psn_seal_types: List[str] = None,
        cross_page_type: str = None,
        sign_date_config: CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfigSignDateConfig = None,
        sign_position_config: CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfigSignPositionConfig = None,
    ):
        self.available_org_seal_types = available_org_seal_types
        self.available_psn_seal_types = available_psn_seal_types
        self.cross_page_type = cross_page_type
        self.sign_date_config = sign_date_config
        self.sign_position_config = sign_position_config

    def validate(self):
        if self.sign_date_config:
            self.sign_date_config.validate()
        if self.sign_position_config:
            self.sign_position_config.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.available_org_seal_types is not None:
            result['availableOrgSealTypes'] = self.available_org_seal_types
        if self.available_psn_seal_types is not None:
            result['availablePsnSealTypes'] = self.available_psn_seal_types
        if self.cross_page_type is not None:
            result['crossPageType'] = self.cross_page_type
        if self.sign_date_config is not None:
            result['signDateConfig'] = self.sign_date_config.to_map()
        if self.sign_position_config is not None:
            result['signPositionConfig'] = self.sign_position_config.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availableOrgSealTypes') is not None:
            self.available_org_seal_types = m.get('availableOrgSealTypes')
        if m.get('availablePsnSealTypes') is not None:
            self.available_psn_seal_types = m.get('availablePsnSealTypes')
        if m.get('crossPageType') is not None:
            self.cross_page_type = m.get('crossPageType')
        if m.get('signDateConfig') is not None:
            temp_model = CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfigSignDateConfig()
            self.sign_date_config = temp_model.from_map(m['signDateConfig'])
        if m.get('signPositionConfig') is not None:
            temp_model = CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfigSignPositionConfig()
            self.sign_position_config = temp_model.from_map(m['signPositionConfig'])
        return self


class CreateSignFlowRequestSignersSignComponentConfig(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        sign_field_component_config: CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfig = None,
    ):
        self.file_id = file_id
        self.sign_field_component_config = sign_field_component_config

    def validate(self):
        if self.sign_field_component_config:
            self.sign_field_component_config.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.sign_field_component_config is not None:
            result['signFieldComponentConfig'] = self.sign_field_component_config.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('signFieldComponentConfig') is not None:
            temp_model = CreateSignFlowRequestSignersSignComponentConfigSignFieldComponentConfig()
            self.sign_field_component_config = temp_model.from_map(m['signFieldComponentConfig'])
        return self


class CreateSignFlowRequestSignersSignConfig(TeaModel):
    def __init__(
        self,
        sign_order: int = None,
    ):
        self.sign_order = sign_order

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.sign_order is not None:
            result['signOrder'] = self.sign_order
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('signOrder') is not None:
            self.sign_order = m.get('signOrder')
        return self


class CreateSignFlowRequestSignersSignerInfo(TeaModel):
    def __init__(
        self,
        psn_mobile: str = None,
        psn_name: str = None,
        user_id: str = None,
    ):
        self.psn_mobile = psn_mobile
        self.psn_name = psn_name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.psn_mobile is not None:
            result['psnMobile'] = self.psn_mobile
        if self.psn_name is not None:
            result['psnName'] = self.psn_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('psnMobile') is not None:
            self.psn_mobile = m.get('psnMobile')
        if m.get('psnName') is not None:
            self.psn_name = m.get('psnName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class CreateSignFlowRequestSigners(TeaModel):
    def __init__(
        self,
        biz_task_id: str = None,
        org_info: CreateSignFlowRequestSignersOrgInfo = None,
        sign_component_config: List[CreateSignFlowRequestSignersSignComponentConfig] = None,
        sign_config: CreateSignFlowRequestSignersSignConfig = None,
        signer_info: CreateSignFlowRequestSignersSignerInfo = None,
        signer_type: str = None,
    ):
        self.biz_task_id = biz_task_id
        self.org_info = org_info
        self.sign_component_config = sign_component_config
        self.sign_config = sign_config
        self.signer_info = signer_info
        self.signer_type = signer_type

    def validate(self):
        if self.org_info:
            self.org_info.validate()
        if self.sign_component_config:
            for k in self.sign_component_config:
                if k:
                    k.validate()
        if self.sign_config:
            self.sign_config.validate()
        if self.signer_info:
            self.signer_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_task_id is not None:
            result['bizTaskId'] = self.biz_task_id
        if self.org_info is not None:
            result['orgInfo'] = self.org_info.to_map()
        result['signComponentConfig'] = []
        if self.sign_component_config is not None:
            for k in self.sign_component_config:
                result['signComponentConfig'].append(k.to_map() if k else None)
        if self.sign_config is not None:
            result['signConfig'] = self.sign_config.to_map()
        if self.signer_info is not None:
            result['signerInfo'] = self.signer_info.to_map()
        if self.signer_type is not None:
            result['signerType'] = self.signer_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizTaskId') is not None:
            self.biz_task_id = m.get('bizTaskId')
        if m.get('orgInfo') is not None:
            temp_model = CreateSignFlowRequestSignersOrgInfo()
            self.org_info = temp_model.from_map(m['orgInfo'])
        self.sign_component_config = []
        if m.get('signComponentConfig') is not None:
            for k in m.get('signComponentConfig'):
                temp_model = CreateSignFlowRequestSignersSignComponentConfig()
                self.sign_component_config.append(temp_model.from_map(k))
        if m.get('signConfig') is not None:
            temp_model = CreateSignFlowRequestSignersSignConfig()
            self.sign_config = temp_model.from_map(m['signConfig'])
        if m.get('signerInfo') is not None:
            temp_model = CreateSignFlowRequestSignersSignerInfo()
            self.signer_info = temp_model.from_map(m['signerInfo'])
        if m.get('signerType') is not None:
            self.signer_type = m.get('signerType')
        return self


class CreateSignFlowRequest(TeaModel):
    def __init__(
        self,
        biz_flow_id: str = None,
        request_id: str = None,
        sign_docs: List[CreateSignFlowRequestSignDocs] = None,
        sign_flow_config: CreateSignFlowRequestSignFlowConfig = None,
        sign_flow_initiator: CreateSignFlowRequestSignFlowInitiator = None,
        signers: List[CreateSignFlowRequestSigners] = None,
    ):
        self.biz_flow_id = biz_flow_id
        self.request_id = request_id
        self.sign_docs = sign_docs
        self.sign_flow_config = sign_flow_config
        self.sign_flow_initiator = sign_flow_initiator
        self.signers = signers

    def validate(self):
        if self.sign_docs:
            for k in self.sign_docs:
                if k:
                    k.validate()
        if self.sign_flow_config:
            self.sign_flow_config.validate()
        if self.sign_flow_initiator:
            self.sign_flow_initiator.validate()
        if self.signers:
            for k in self.signers:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        result['signDocs'] = []
        if self.sign_docs is not None:
            for k in self.sign_docs:
                result['signDocs'].append(k.to_map() if k else None)
        if self.sign_flow_config is not None:
            result['signFlowConfig'] = self.sign_flow_config.to_map()
        if self.sign_flow_initiator is not None:
            result['signFlowInitiator'] = self.sign_flow_initiator.to_map()
        result['signers'] = []
        if self.signers is not None:
            for k in self.signers:
                result['signers'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        self.sign_docs = []
        if m.get('signDocs') is not None:
            for k in m.get('signDocs'):
                temp_model = CreateSignFlowRequestSignDocs()
                self.sign_docs.append(temp_model.from_map(k))
        if m.get('signFlowConfig') is not None:
            temp_model = CreateSignFlowRequestSignFlowConfig()
            self.sign_flow_config = temp_model.from_map(m['signFlowConfig'])
        if m.get('signFlowInitiator') is not None:
            temp_model = CreateSignFlowRequestSignFlowInitiator()
            self.sign_flow_initiator = temp_model.from_map(m['signFlowInitiator'])
        self.signers = []
        if m.get('signers') is not None:
            for k in m.get('signers'):
                temp_model = CreateSignFlowRequestSigners()
                self.signers.append(temp_model.from_map(k))
        return self


class CreateSignFlowResponseBodyResultData(TeaModel):
    def __init__(
        self,
        auto_start_error_msg: str = None,
        biz_flow_id: str = None,
        initiate_url: str = None,
        sign_flow_id: str = None,
        sign_flow_status: str = None,
    ):
        self.auto_start_error_msg = auto_start_error_msg
        self.biz_flow_id = biz_flow_id
        self.initiate_url = initiate_url
        self.sign_flow_id = sign_flow_id
        self.sign_flow_status = sign_flow_status

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.auto_start_error_msg is not None:
            result['autoStartErrorMsg'] = self.auto_start_error_msg
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.initiate_url is not None:
            result['initiateUrl'] = self.initiate_url
        if self.sign_flow_id is not None:
            result['signFlowId'] = self.sign_flow_id
        if self.sign_flow_status is not None:
            result['signFlowStatus'] = self.sign_flow_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('autoStartErrorMsg') is not None:
            self.auto_start_error_msg = m.get('autoStartErrorMsg')
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('initiateUrl') is not None:
            self.initiate_url = m.get('initiateUrl')
        if m.get('signFlowId') is not None:
            self.sign_flow_id = m.get('signFlowId')
        if m.get('signFlowStatus') is not None:
            self.sign_flow_status = m.get('signFlowStatus')
        return self


class CreateSignFlowResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateSignFlowResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateSignFlowResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateSignFlowResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateSignFlowResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateSignFlowResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateSignFlowResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateSignFlowResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateSignFlowResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateTemplateProcessTaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateTemplateProcessTaskRequestFillData(TeaModel):
    def __init__(
        self,
        struct_key: str = None,
        struct_value: str = None,
    ):
        self.struct_key = struct_key
        self.struct_value = struct_value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.struct_key is not None:
            result['structKey'] = self.struct_key
        if self.struct_value is not None:
            result['structValue'] = self.struct_value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('structKey') is not None:
            self.struct_key = m.get('structKey')
        if m.get('structValue') is not None:
            self.struct_value = m.get('structValue')
        return self


class CreateTemplateProcessTaskRequest(TeaModel):
    def __init__(
        self,
        fill_data: List[CreateTemplateProcessTaskRequestFillData] = None,
        form_id: str = None,
        mode: str = None,
    ):
        self.fill_data = fill_data
        self.form_id = form_id
        self.mode = mode

    def validate(self):
        if self.fill_data:
            for k in self.fill_data:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['fillData'] = []
        if self.fill_data is not None:
            for k in self.fill_data:
                result['fillData'].append(k.to_map() if k else None)
        if self.form_id is not None:
            result['formId'] = self.form_id
        if self.mode is not None:
            result['mode'] = self.mode
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.fill_data = []
        if m.get('fillData') is not None:
            for k in m.get('fillData'):
                temp_model = CreateTemplateProcessTaskRequestFillData()
                self.fill_data.append(temp_model.from_map(k))
        if m.get('formId') is not None:
            self.form_id = m.get('formId')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        return self


class CreateTemplateProcessTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        download_url: str = None,
        fill_task_id: str = None,
        mode: str = None,
        render_task_id: str = None,
    ):
        self.download_url = download_url
        self.fill_task_id = fill_task_id
        self.mode = mode
        self.render_task_id = render_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.download_url is not None:
            result['downloadUrl'] = self.download_url
        if self.fill_task_id is not None:
            result['fillTaskId'] = self.fill_task_id
        if self.mode is not None:
            result['mode'] = self.mode
        if self.render_task_id is not None:
            result['renderTaskId'] = self.render_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('downloadUrl') is not None:
            self.download_url = m.get('downloadUrl')
        if m.get('fillTaskId') is not None:
            self.fill_task_id = m.get('fillTaskId')
        if m.get('mode') is not None:
            self.mode = m.get('mode')
        if m.get('renderTaskId') is not None:
            self.render_task_id = m.get('renderTaskId')
        return self


class CreateTemplateProcessTaskResponseBody(TeaModel):
    def __init__(
        self,
        error_code: str = None,
        error_msg: str = None,
        result: CreateTemplateProcessTaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.error_code = error_code
        self.error_msg = error_msg
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.error_code is not None:
            result['errorCode'] = self.error_code
        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')
        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')
        if m.get('result') is not None:
            temp_model = CreateTemplateProcessTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateTemplateProcessTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateTemplateProcessTaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateTemplateProcessTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateTemplateSignFlowHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo(TeaModel):
    def __init__(
        self,
        psn_mobile: str = None,
        psn_name: str = None,
        user_id: str = None,
    ):
        # 个人手机号（条件必填）
        self.psn_mobile = psn_mobile
        # 个人姓名（条件必填）
        self.psn_name = psn_name
        # 经办人/个人的 OA 员工 UserID（条件必填，与 psnMobile + psnName 二选一）
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.psn_mobile is not None:
            result['psnMobile'] = self.psn_mobile
        if self.psn_name is not None:
            result['psnName'] = self.psn_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('psnMobile') is not None:
            self.psn_mobile = m.get('psnMobile')
        if m.get('psnName') is not None:
            self.psn_name = m.get('psnName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class CreateTemplateSignFlowRequestFillerAssignments(TeaModel):
    def __init__(
        self,
        biz_fill_task_id: str = None,
        filler_id: str = None,
        filler_info: CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo = None,
    ):
        # 调用方填写任务业务 ID。
        self.biz_fill_task_id = biz_fill_task_id
        # 模板填写方 ID。
        self.filler_id = filler_id
        # 动态填写方未跳过时必填；预填覆盖该方全部必填控件并跳过时可省略，但仍需 fillerId。
        self.filler_info = filler_info

    def validate(self):
        if self.filler_info:
            self.filler_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_fill_task_id is not None:
            result['bizFillTaskId'] = self.biz_fill_task_id
        if self.filler_id is not None:
            result['fillerId'] = self.filler_id
        if self.filler_info is not None:
            result['fillerInfo'] = self.filler_info.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFillTaskId') is not None:
            self.biz_fill_task_id = m.get('bizFillTaskId')
        if m.get('fillerId') is not None:
            self.filler_id = m.get('fillerId')
        if m.get('fillerInfo') is not None:
            temp_model = CreateTemplateSignFlowRequestFillerAssignmentsFillerInfo()
            self.filler_info = temp_model.from_map(m['fillerInfo'])
        return self


class CreateTemplateSignFlowRequestPrefillDataComponents(TeaModel):
    def __init__(
        self,
        component_id: str = None,
        value: str = None,
    ):
        # 当前发布版本的控件 ID。
        self.component_id = component_id
        # 本注册 schema 统一使用字符串：TEXT/IMAGE 传字符串，NUMBER 传十进制字符串（如 123.45），DATE 传 yyyy-MM-dd；禁止 null、对象和数组。后端 Object 字段同时支持 NUMBER 的 JSON 数字，若需在网关保留该形式，应先确认注册平台的联合类型配置。
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.component_id is not None:
            result['componentId'] = self.component_id
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('componentId') is not None:
            self.component_id = m.get('componentId')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class CreateTemplateSignFlowRequestPrefillData(TeaModel):
    def __init__(
        self,
        components: List[CreateTemplateSignFlowRequestPrefillDataComponents] = None,
        file_template_id: str = None,
    ):
        # 普通控件预填值。
        self.components = components
        # 当前发布版本引用的文件模板 ID。
        self.file_template_id = file_template_id

    def validate(self):
        if self.components:
            for k in self.components:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['components'] = []
        if self.components is not None:
            for k in self.components:
                result['components'].append(k.to_map() if k else None)
        if self.file_template_id is not None:
            result['fileTemplateId'] = self.file_template_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.components = []
        if m.get('components') is not None:
            for k in m.get('components'):
                temp_model = CreateTemplateSignFlowRequestPrefillDataComponents()
                self.components.append(temp_model.from_map(k))
        if m.get('fileTemplateId') is not None:
            self.file_template_id = m.get('fileTemplateId')
        return self


class CreateTemplateSignFlowRequestSignFlowConfig(TeaModel):
    def __init__(
        self,
        auto_start: bool = None,
        is_ordered_sign: bool = None,
        sign_flow_name: str = None,
    ):
        # 兼容字段，本接口忽略；填写任务全部完成或跳过后异步启动签署。
        self.auto_start = auto_start
        # 兼容字段，本接口忽略；签署顺序继承模板配置。
        self.is_ordered_sign = is_ordered_sign
        # 仅当模板名称规则为 SPECIFIED_AT_USE 时必填，最多 512 字符；PRESET_PATTERN 时忽略该字段。
        self.sign_flow_name = sign_flow_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.auto_start is not None:
            result['autoStart'] = self.auto_start
        if self.is_ordered_sign is not None:
            result['isOrderedSign'] = self.is_ordered_sign
        if self.sign_flow_name is not None:
            result['signFlowName'] = self.sign_flow_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('autoStart') is not None:
            self.auto_start = m.get('autoStart')
        if m.get('isOrderedSign') is not None:
            self.is_ordered_sign = m.get('isOrderedSign')
        if m.get('signFlowName') is not None:
            self.sign_flow_name = m.get('signFlowName')
        return self


class CreateTemplateSignFlowRequestSignFlowInitiator(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
        user_id: str = None,
    ):
        # 可选；传入时必须与模板所属主体 ID 一致。
        self.company_id = company_id
        # 可选；传入时必须与模板所属主体名称一致。
        self.org_name = org_name
        # 经办人/个人发起方的 OA 员工 UserID（必填）
        # 
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
    ):
        # 企业ID（详情返回，创建时非必填）
        self.company_id = company_id
        # 企业名称（条件必填）
        self.org_name = org_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        return self


class CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo(TeaModel):
    def __init__(
        self,
        psn_mobile: str = None,
        psn_name: str = None,
        user_id: str = None,
    ):
        # 个人手机号（条件必填）
        self.psn_mobile = psn_mobile
        # 个人姓名（条件必填）
        self.psn_name = psn_name
        # 经办人/个人的 OA 员工 UserID（条件必填，与 psnMobile + psnName 二选一）
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.psn_mobile is not None:
            result['psnMobile'] = self.psn_mobile
        if self.psn_name is not None:
            result['psnName'] = self.psn_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('psnMobile') is not None:
            self.psn_mobile = m.get('psnMobile')
        if m.get('psnName') is not None:
            self.psn_name = m.get('psnName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class CreateTemplateSignFlowRequestSignerAssignments(TeaModel):
    def __init__(
        self,
        biz_task_id: str = None,
        org_info: CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo = None,
        signer_id: str = None,
        signer_info: CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo = None,
    ):
        # 调用方签署任务业务 ID。
        self.biz_task_id = biz_task_id
        # 动态企业签署方必填 orgName；可选 companyId 必须与 orgName 匹配。
        self.org_info = org_info
        # 模板签署方 ID。
        self.signer_id = signer_id
        # 动态签署方必填；OA userId 与 psnMobile + psnName 二选一。
        self.signer_info = signer_info

    def validate(self):
        if self.org_info:
            self.org_info.validate()
        if self.signer_info:
            self.signer_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_task_id is not None:
            result['bizTaskId'] = self.biz_task_id
        if self.org_info is not None:
            result['orgInfo'] = self.org_info.to_map()
        if self.signer_id is not None:
            result['signerId'] = self.signer_id
        if self.signer_info is not None:
            result['signerInfo'] = self.signer_info.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizTaskId') is not None:
            self.biz_task_id = m.get('bizTaskId')
        if m.get('orgInfo') is not None:
            temp_model = CreateTemplateSignFlowRequestSignerAssignmentsOrgInfo()
            self.org_info = temp_model.from_map(m['orgInfo'])
        if m.get('signerId') is not None:
            self.signer_id = m.get('signerId')
        if m.get('signerInfo') is not None:
            temp_model = CreateTemplateSignFlowRequestSignerAssignmentsSignerInfo()
            self.signer_info = temp_model.from_map(m['signerInfo'])
        return self


class CreateTemplateSignFlowRequest(TeaModel):
    def __init__(
        self,
        biz_flow_id: str = None,
        corp_id: str = None,
        filler_assignments: List[CreateTemplateSignFlowRequestFillerAssignments] = None,
        prefill_data: List[CreateTemplateSignFlowRequestPrefillData] = None,
        request_id: str = None,
        sign_flow_config: CreateTemplateSignFlowRequestSignFlowConfig = None,
        sign_flow_initiator: CreateTemplateSignFlowRequestSignFlowInitiator = None,
        signer_assignments: List[CreateTemplateSignFlowRequestSignerAssignments] = None,
        template_id: str = None,
        user_id: str = None,
        version_id: str = None,
    ):
        # 组织内唯一的业务流程幂等键。
        # 
        # This parameter is required.
        self.biz_flow_id = biz_flow_id
        # 企业ID（非必填，未传时从系统参数 orgId 转换获取）
        self.corp_id = corp_id
        # 按 fillerId 分配动态填写方；固定填写方和发起人本人不允许通过该参数替换身份。
        self.filler_assignments = filler_assignments
        # 普通控件预填。某填写方有任意预填时必须显式覆盖该方全部必填控件，其任务记为 SKIPPED；不支持表格组。
        self.prefill_data = prefill_data
        # 请求ID（非必填，用于链路追踪。未传时由服务端自动生成）
        self.request_id = request_id
        # 名称规则为 SPECIFIED_AT_USE 时必须传入名称。
        self.sign_flow_config = sign_flow_config
        # 实际发起人。
        # 
        # This parameter is required.
        self.sign_flow_initiator = sign_flow_initiator
        # 按 signerId 分配动态签署方；固定签署方身份继承模板。
        self.signer_assignments = signer_assignments
        # 模板 ID。
        # 
        # This parameter is required.
        self.template_id = template_id
        # 操作人userId（非必填，用于日志追踪）
        self.user_id = user_id
        # 调用方读取到的当前发布版本 ID。
        # 
        # This parameter is required.
        self.version_id = version_id

    def validate(self):
        if self.filler_assignments:
            for k in self.filler_assignments:
                if k:
                    k.validate()
        if self.prefill_data:
            for k in self.prefill_data:
                if k:
                    k.validate()
        if self.sign_flow_config:
            self.sign_flow_config.validate()
        if self.sign_flow_initiator:
            self.sign_flow_initiator.validate()
        if self.signer_assignments:
            for k in self.signer_assignments:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        result['fillerAssignments'] = []
        if self.filler_assignments is not None:
            for k in self.filler_assignments:
                result['fillerAssignments'].append(k.to_map() if k else None)
        result['prefillData'] = []
        if self.prefill_data is not None:
            for k in self.prefill_data:
                result['prefillData'].append(k.to_map() if k else None)
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.sign_flow_config is not None:
            result['signFlowConfig'] = self.sign_flow_config.to_map()
        if self.sign_flow_initiator is not None:
            result['signFlowInitiator'] = self.sign_flow_initiator.to_map()
        result['signerAssignments'] = []
        if self.signer_assignments is not None:
            for k in self.signer_assignments:
                result['signerAssignments'].append(k.to_map() if k else None)
        if self.template_id is not None:
            result['templateId'] = self.template_id
        if self.user_id is not None:
            result['userId'] = self.user_id
        if self.version_id is not None:
            result['versionId'] = self.version_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        self.filler_assignments = []
        if m.get('fillerAssignments') is not None:
            for k in m.get('fillerAssignments'):
                temp_model = CreateTemplateSignFlowRequestFillerAssignments()
                self.filler_assignments.append(temp_model.from_map(k))
        self.prefill_data = []
        if m.get('prefillData') is not None:
            for k in m.get('prefillData'):
                temp_model = CreateTemplateSignFlowRequestPrefillData()
                self.prefill_data.append(temp_model.from_map(k))
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('signFlowConfig') is not None:
            temp_model = CreateTemplateSignFlowRequestSignFlowConfig()
            self.sign_flow_config = temp_model.from_map(m['signFlowConfig'])
        if m.get('signFlowInitiator') is not None:
            temp_model = CreateTemplateSignFlowRequestSignFlowInitiator()
            self.sign_flow_initiator = temp_model.from_map(m['signFlowInitiator'])
        self.signer_assignments = []
        if m.get('signerAssignments') is not None:
            for k in m.get('signerAssignments'):
                temp_model = CreateTemplateSignFlowRequestSignerAssignments()
                self.signer_assignments.append(temp_model.from_map(k))
        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        if m.get('versionId') is not None:
            self.version_id = m.get('versionId')
        return self


class CreateTemplateSignFlowResponseBodyResultData(TeaModel):
    def __init__(
        self,
        biz_flow_id: str = None,
        company_id: str = None,
        create_time: int = None,
        sign_flow_id: str = None,
        sign_flow_status: str = None,
        template_id: str = None,
        version_id: str = None,
    ):
        # 调用方业务流程 ID。
        self.biz_flow_id = biz_flow_id
        # 模板所属主体 ID。
        self.company_id = company_id
        # 流程创建时间，毫秒。
        self.create_time = create_time
        # 签署流程 ID。
        self.sign_flow_id = sign_flow_id
        # 首次创建固定返回 filling；相同 bizFlowId 重试时返回已有流程的当前状态。
        self.sign_flow_status = sign_flow_status
        # 模板 ID。
        self.template_id = template_id
        # 实际使用版本 ID。
        self.version_id = version_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.sign_flow_id is not None:
            result['signFlowId'] = self.sign_flow_id
        if self.sign_flow_status is not None:
            result['signFlowStatus'] = self.sign_flow_status
        if self.template_id is not None:
            result['templateId'] = self.template_id
        if self.version_id is not None:
            result['versionId'] = self.version_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('signFlowId') is not None:
            self.sign_flow_id = m.get('signFlowId')
        if m.get('signFlowStatus') is not None:
            self.sign_flow_status = m.get('signFlowStatus')
        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')
        if m.get('versionId') is not None:
            self.version_id = m.get('versionId')
        return self


class CreateTemplateSignFlowResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: CreateTemplateSignFlowResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = CreateTemplateSignFlowResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class CreateTemplateSignFlowResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateTemplateSignFlowResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateTemplateSignFlowResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class CreateTemplateSignFlowResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateTemplateSignFlowResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = CreateTemplateSignFlowResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class DeleteChecklistRuleHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class DeleteChecklistRuleRequest(TeaModel):
    def __init__(self):
        pass

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        return self


class DeleteChecklistRuleResponseBody(TeaModel):
    def __init__(
        self,
        data: str = None,
    ):
        self.data = data

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')
        return self


class DeleteChecklistRuleResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: DeleteChecklistRuleResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = DeleteChecklistRuleResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class DeleteReviewChecklistHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class DeleteReviewChecklistRequest(TeaModel):
    def __init__(self):
        pass

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        return self


class DeleteReviewChecklistResponseBody(TeaModel):
    def __init__(
        self,
        data: str = None,
    ):
        self.data = data

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')
        return self


class DeleteReviewChecklistResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: DeleteReviewChecklistResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = DeleteReviewChecklistResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class EsignQueryApprovalInfoHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class EsignQueryApprovalInfoRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        esign_flow_id: str = None,
        union_id: str = None,
    ):
        self.corp_id = corp_id
        self.esign_flow_id = esign_flow_id
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.esign_flow_id is not None:
            result['esignFlowId'] = self.esign_flow_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('esignFlowId') is not None:
            self.esign_flow_id = m.get('esignFlowId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class EsignQueryApprovalInfoResponseBodyResult(TeaModel):
    def __init__(
        self,
        bpms_process_business_id: str = None,
        bpms_process_instance_id: str = None,
        bpms_process_instance_url: str = None,
    ):
        self.bpms_process_business_id = bpms_process_business_id
        self.bpms_process_instance_id = bpms_process_instance_id
        self.bpms_process_instance_url = bpms_process_instance_url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bpms_process_business_id is not None:
            result['bpmsProcessBusinessId'] = self.bpms_process_business_id
        if self.bpms_process_instance_id is not None:
            result['bpmsProcessInstanceId'] = self.bpms_process_instance_id
        if self.bpms_process_instance_url is not None:
            result['bpmsProcessInstanceUrl'] = self.bpms_process_instance_url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bpmsProcessBusinessId') is not None:
            self.bpms_process_business_id = m.get('bpmsProcessBusinessId')
        if m.get('bpmsProcessInstanceId') is not None:
            self.bpms_process_instance_id = m.get('bpmsProcessInstanceId')
        if m.get('bpmsProcessInstanceUrl') is not None:
            self.bpms_process_instance_url = m.get('bpmsProcessInstanceUrl')
        return self


class EsignQueryApprovalInfoResponseBody(TeaModel):
    def __init__(
        self,
        result: EsignQueryApprovalInfoResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = EsignQueryApprovalInfoResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class EsignQueryApprovalInfoResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: EsignQueryApprovalInfoResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = EsignQueryApprovalInfoResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class EsignQueryGrantInfoHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class EsignQueryGrantInfoRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        extension: Dict[str, str] = None,
        union_id: str = None,
    ):
        self.corp_id = corp_id
        self.extension = extension
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.extension is not None:
            result['extension'] = self.extension
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class EsignQueryGrantInfoResponseBodyResult(TeaModel):
    def __init__(
        self,
        legal_person: str = None,
        mobile_phone_number: str = None,
        org_name: str = None,
        state_code: str = None,
        unified_social_credit: str = None,
        user_name: str = None,
    ):
        self.legal_person = legal_person
        self.mobile_phone_number = mobile_phone_number
        self.org_name = org_name
        self.state_code = state_code
        self.unified_social_credit = unified_social_credit
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.legal_person is not None:
            result['legalPerson'] = self.legal_person
        if self.mobile_phone_number is not None:
            result['mobilePhoneNumber'] = self.mobile_phone_number
        if self.org_name is not None:
            result['orgName'] = self.org_name
        if self.state_code is not None:
            result['stateCode'] = self.state_code
        if self.unified_social_credit is not None:
            result['unifiedSocialCredit'] = self.unified_social_credit
        if self.user_name is not None:
            result['userName'] = self.user_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('legalPerson') is not None:
            self.legal_person = m.get('legalPerson')
        if m.get('mobilePhoneNumber') is not None:
            self.mobile_phone_number = m.get('mobilePhoneNumber')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        if m.get('stateCode') is not None:
            self.state_code = m.get('stateCode')
        if m.get('unifiedSocialCredit') is not None:
            self.unified_social_credit = m.get('unifiedSocialCredit')
        if m.get('userName') is not None:
            self.user_name = m.get('userName')
        return self


class EsignQueryGrantInfoResponseBody(TeaModel):
    def __init__(
        self,
        result: EsignQueryGrantInfoResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = EsignQueryGrantInfoResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class EsignQueryGrantInfoResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: EsignQueryGrantInfoResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = EsignQueryGrantInfoResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class EsignQueryIdentityByTicketHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class EsignQueryIdentityByTicketRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        extension: Dict[str, str] = None,
        ticket: str = None,
    ):
        # This parameter is required.
        self.corp_id = corp_id
        self.extension = extension
        # This parameter is required.
        self.ticket = ticket

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.extension is not None:
            result['extension'] = self.extension
        if self.ticket is not None:
            result['ticket'] = self.ticket
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        if m.get('ticket') is not None:
            self.ticket = m.get('ticket')
        return self


class EsignQueryIdentityByTicketResponseBodyResult(TeaModel):
    def __init__(
        self,
        union_id: str = None,
    ):
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class EsignQueryIdentityByTicketResponseBody(TeaModel):
    def __init__(
        self,
        result: EsignQueryIdentityByTicketResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = EsignQueryIdentityByTicketResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class EsignQueryIdentityByTicketResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: EsignQueryIdentityByTicketResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = EsignQueryIdentityByTicketResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class EsignSyncEventHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class EsignSyncEventRequest(TeaModel):
    def __init__(
        self,
        action: str = None,
        corp_id: str = None,
        esign_data: str = None,
        extension: Dict[str, str] = None,
        union_id: str = None,
    ):
        # This parameter is required.
        self.action = action
        self.corp_id = corp_id
        self.esign_data = esign_data
        self.extension = extension
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.action is not None:
            result['action'] = self.action
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.esign_data is not None:
            result['esignData'] = self.esign_data
        if self.extension is not None:
            result['extension'] = self.extension
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('esignData') is not None:
            self.esign_data = m.get('esignData')
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class EsignSyncEventResponseBodyResult(TeaModel):
    def __init__(
        self,
        message: str = None,
    ):
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.message is not None:
            result['message'] = self.message
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('message') is not None:
            self.message = m.get('message')
        return self


class EsignSyncEventResponseBody(TeaModel):
    def __init__(
        self,
        result: EsignSyncEventResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = EsignSyncEventResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class EsignSyncEventResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: EsignSyncEventResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = EsignSyncEventResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class EsignUserVerifyHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class EsignUserVerifyRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        union_id: str = None,
    ):
        # This parameter is required.
        self.corp_id = corp_id
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class EsignUserVerifyResponseBodyResult(TeaModel):
    def __init__(
        self,
        can_access: bool = None,
    ):
        self.can_access = can_access

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.can_access is not None:
            result['canAccess'] = self.can_access
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('canAccess') is not None:
            self.can_access = m.get('canAccess')
        return self


class EsignUserVerifyResponseBody(TeaModel):
    def __init__(
        self,
        result: EsignUserVerifyResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = EsignUserVerifyResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class EsignUserVerifyResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: EsignUserVerifyResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = EsignUserVerifyResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class FinishReviewOrderHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class FinishReviewOrderRequestEndFiles(TeaModel):
    def __init__(
        self,
        file_name: str = None,
        file_size: str = None,
        file_type: str = None,
        file_version: int = None,
        url: str = None,
    ):
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.file_version = file_version
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.file_version is not None:
            result['fileVersion'] = self.file_version
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('fileVersion') is not None:
            self.file_version = m.get('fileVersion')
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class FinishReviewOrderRequest(TeaModel):
    def __init__(
        self,
        end_files: List[FinishReviewOrderRequestEndFiles] = None,
        extension: str = None,
        order_id: str = None,
    ):
        self.end_files = end_files
        self.extension = extension
        self.order_id = order_id

    def validate(self):
        if self.end_files:
            for k in self.end_files:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['endFiles'] = []
        if self.end_files is not None:
            for k in self.end_files:
                result['endFiles'].append(k.to_map() if k else None)
        if self.extension is not None:
            result['extension'] = self.extension
        if self.order_id is not None:
            result['orderId'] = self.order_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.end_files = []
        if m.get('endFiles') is not None:
            for k in m.get('endFiles'):
                temp_model = FinishReviewOrderRequestEndFiles()
                self.end_files.append(temp_model.from_map(k))
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        if m.get('orderId') is not None:
            self.order_id = m.get('orderId')
        return self


class FinishReviewOrderResponseBody(TeaModel):
    def __init__(
        self,
        success: bool = None,
    ):
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class FinishReviewOrderResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: FinishReviewOrderResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = FinishReviewOrderResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetAsyncCreateContractAnalysisHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetAsyncCreateContractAnalysisRequestFileInfo(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
        url: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class GetAsyncCreateContractAnalysisRequest(TeaModel):
    def __init__(
        self,
        file_info: GetAsyncCreateContractAnalysisRequestFileInfo = None,
        originator_user_id: str = None,
    ):
        self.file_info = file_info
        self.originator_user_id = originator_user_id

    def validate(self):
        if self.file_info:
            self.file_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_info is not None:
            result['fileInfo'] = self.file_info.to_map()
        if self.originator_user_id is not None:
            result['originatorUserId'] = self.originator_user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileInfo') is not None:
            temp_model = GetAsyncCreateContractAnalysisRequestFileInfo()
            self.file_info = temp_model.from_map(m['fileInfo'])
        if m.get('originatorUserId') is not None:
            self.originator_user_id = m.get('originatorUserId')
        return self


class GetAsyncCreateContractAnalysisResponseBody(TeaModel):
    def __init__(
        self,
        analysis_status: str = None,
        company_list: List[str] = None,
        review_positions: List[str] = None,
        review_type: str = None,
        word_count: int = None,
    ):
        self.analysis_status = analysis_status
        self.company_list = company_list
        self.review_positions = review_positions
        self.review_type = review_type
        self.word_count = word_count

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.analysis_status is not None:
            result['analysisStatus'] = self.analysis_status
        if self.company_list is not None:
            result['companyList'] = self.company_list
        if self.review_positions is not None:
            result['reviewPositions'] = self.review_positions
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        if self.word_count is not None:
            result['wordCount'] = self.word_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisStatus') is not None:
            self.analysis_status = m.get('analysisStatus')
        if m.get('companyList') is not None:
            self.company_list = m.get('companyList')
        if m.get('reviewPositions') is not None:
            self.review_positions = m.get('reviewPositions')
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        if m.get('wordCount') is not None:
            self.word_count = m.get('wordCount')
        return self


class GetAsyncCreateContractAnalysisResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetAsyncCreateContractAnalysisResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetAsyncCreateContractAnalysisResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetContractAnalysisResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetContractAnalysisResultRequestFileInfo(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
        url: str = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class GetContractAnalysisResultRequest(TeaModel):
    def __init__(
        self,
        file_info: GetContractAnalysisResultRequestFileInfo = None,
        originator_user_id: str = None,
    ):
        self.file_info = file_info
        self.originator_user_id = originator_user_id

    def validate(self):
        if self.file_info:
            self.file_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_info is not None:
            result['fileInfo'] = self.file_info.to_map()
        if self.originator_user_id is not None:
            result['originatorUserId'] = self.originator_user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileInfo') is not None:
            temp_model = GetContractAnalysisResultRequestFileInfo()
            self.file_info = temp_model.from_map(m['fileInfo'])
        if m.get('originatorUserId') is not None:
            self.originator_user_id = m.get('originatorUserId')
        return self


class GetContractAnalysisResultResponseBody(TeaModel):
    def __init__(
        self,
        company_list: List[str] = None,
        review_positions: List[str] = None,
        review_type: str = None,
        word_count: int = None,
    ):
        self.company_list = company_list
        self.review_positions = review_positions
        self.review_type = review_type
        self.word_count = word_count

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_list is not None:
            result['companyList'] = self.company_list
        if self.review_positions is not None:
            result['reviewPositions'] = self.review_positions
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        if self.word_count is not None:
            result['wordCount'] = self.word_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyList') is not None:
            self.company_list = m.get('companyList')
        if m.get('reviewPositions') is not None:
            self.review_positions = m.get('reviewPositions')
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        if m.get('wordCount') is not None:
            self.word_count = m.get('wordCount')
        return self


class GetContractAnalysisResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetContractAnalysisResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetContractAnalysisResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetContractReviewBenefitHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetContractReviewBenefitRequest(TeaModel):
    def __init__(
        self,
        review_type: str = None,
        task_id: str = None,
    ):
        # This parameter is required.
        self.review_type = review_type
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class GetContractReviewBenefitResponseBodyResultBenefitResponses(TeaModel):
    def __init__(
        self,
        code: str = None,
        rest_benefit: int = None,
        used_benefit: int = None,
    ):
        self.code = code
        self.rest_benefit = rest_benefit
        self.used_benefit = used_benefit

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.rest_benefit is not None:
            result['restBenefit'] = self.rest_benefit
        if self.used_benefit is not None:
            result['usedBenefit'] = self.used_benefit
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('restBenefit') is not None:
            self.rest_benefit = m.get('restBenefit')
        if m.get('usedBenefit') is not None:
            self.used_benefit = m.get('usedBenefit')
        return self


class GetContractReviewBenefitResponseBodyResult(TeaModel):
    def __init__(
        self,
        benefit_responses: List[GetContractReviewBenefitResponseBodyResultBenefitResponses] = None,
    ):
        self.benefit_responses = benefit_responses

    def validate(self):
        if self.benefit_responses:
            for k in self.benefit_responses:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['benefitResponses'] = []
        if self.benefit_responses is not None:
            for k in self.benefit_responses:
                result['benefitResponses'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.benefit_responses = []
        if m.get('benefitResponses') is not None:
            for k in m.get('benefitResponses'):
                temp_model = GetContractReviewBenefitResponseBodyResultBenefitResponses()
                self.benefit_responses.append(temp_model.from_map(k))
        return self


class GetContractReviewBenefitResponseBody(TeaModel):
    def __init__(
        self,
        result: GetContractReviewBenefitResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetContractReviewBenefitResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class GetContractReviewBenefitResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetContractReviewBenefitResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetContractReviewBenefitResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetContractReviewResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetContractReviewResultRequestBody(TeaModel):
    def __init__(
        self,
        review_type: str = None,
        task_id: str = None,
    ):
        # This parameter is required.
        self.review_type = review_type
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class GetContractReviewResultRequest(TeaModel):
    def __init__(
        self,
        body: GetContractReviewResultRequestBody = None,
    ):
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = GetContractReviewResultRequestBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetContractReviewResultShrinkRequest(TeaModel):
    def __init__(
        self,
        body_shrink: str = None,
    ):
        self.body_shrink = body_shrink

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.body_shrink is not None:
            result['body'] = self.body_shrink
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body_shrink = m.get('body')
        return self


class GetContractReviewResultResponseBodyResultAnnotationsCommentTexts(TeaModel):
    def __init__(
        self,
        remark: str = None,
        risk_level: str = None,
        text: str = None,
    ):
        self.remark = remark
        self.risk_level = risk_level
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.remark is not None:
            result['remark'] = self.remark
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.text is not None:
            result['text'] = self.text
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('remark') is not None:
            self.remark = m.get('remark')
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('text') is not None:
            self.text = m.get('text')
        return self


class GetContractReviewResultResponseBodyResultAnnotations(TeaModel):
    def __init__(
        self,
        comment_texts: List[GetContractReviewResultResponseBodyResultAnnotationsCommentTexts] = None,
        id: int = None,
        original_text: str = None,
        paragraph: str = None,
        risk_level: str = None,
        status: bool = None,
    ):
        self.comment_texts = comment_texts
        self.id = id
        self.original_text = original_text
        self.paragraph = paragraph
        self.risk_level = risk_level
        self.status = status

    def validate(self):
        if self.comment_texts:
            for k in self.comment_texts:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['commentTexts'] = []
        if self.comment_texts is not None:
            for k in self.comment_texts:
                result['commentTexts'].append(k.to_map() if k else None)
        if self.id is not None:
            result['id'] = self.id
        if self.original_text is not None:
            result['originalText'] = self.original_text
        if self.paragraph is not None:
            result['paragraph'] = self.paragraph
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.comment_texts = []
        if m.get('commentTexts') is not None:
            for k in m.get('commentTexts'):
                temp_model = GetContractReviewResultResponseBodyResultAnnotationsCommentTexts()
                self.comment_texts.append(temp_model.from_map(k))
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('originalText') is not None:
            self.original_text = m.get('originalText')
        if m.get('paragraph') is not None:
            self.paragraph = m.get('paragraph')
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('status') is not None:
            self.status = m.get('status')
        return self


class GetContractReviewResultResponseBodyResultSummary(TeaModel):
    def __init__(
        self,
        risk_level: str = None,
        summary: str = None,
    ):
        self.risk_level = risk_level
        self.summary = summary

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.summary is not None:
            result['summary'] = self.summary
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('summary') is not None:
            self.summary = m.get('summary')
        return self


class GetContractReviewResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        annotations: List[GetContractReviewResultResponseBodyResultAnnotations] = None,
        clear_word_path: str = None,
        review_type: str = None,
        status: str = None,
        summary: GetContractReviewResultResponseBodyResultSummary = None,
        word_path: str = None,
    ):
        self.annotations = annotations
        self.clear_word_path = clear_word_path
        self.review_type = review_type
        self.status = status
        self.summary = summary
        self.word_path = word_path

    def validate(self):
        if self.annotations:
            for k in self.annotations:
                if k:
                    k.validate()
        if self.summary:
            self.summary.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['annotations'] = []
        if self.annotations is not None:
            for k in self.annotations:
                result['annotations'].append(k.to_map() if k else None)
        if self.clear_word_path is not None:
            result['clearWordPath'] = self.clear_word_path
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        if self.status is not None:
            result['status'] = self.status
        if self.summary is not None:
            result['summary'] = self.summary.to_map()
        if self.word_path is not None:
            result['wordPath'] = self.word_path
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.annotations = []
        if m.get('annotations') is not None:
            for k in m.get('annotations'):
                temp_model = GetContractReviewResultResponseBodyResultAnnotations()
                self.annotations.append(temp_model.from_map(k))
        if m.get('clearWordPath') is not None:
            self.clear_word_path = m.get('clearWordPath')
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('summary') is not None:
            temp_model = GetContractReviewResultResponseBodyResultSummary()
            self.summary = temp_model.from_map(m['summary'])
        if m.get('wordPath') is not None:
            self.word_path = m.get('wordPath')
        return self


class GetContractReviewResultResponseBody(TeaModel):
    def __init__(
        self,
        result: GetContractReviewResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetContractReviewResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class GetContractReviewResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetContractReviewResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetContractReviewResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetContractReviewResultsHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetContractReviewResultsRequest(TeaModel):
    def __init__(
        self,
        review_id: str = None,
        session_id: str = None,
    ):
        self.review_id = review_id
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.session_id is not None:
            result['session_id'] = self.session_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('session_id') is not None:
            self.session_id = m.get('session_id')
        return self


class GetContractReviewResultsResponseBodyDataReportAllIssues(TeaModel):
    def __init__(
        self,
        builtin: bool = None,
        check_type: str = None,
        clause_location: str = None,
        clause_quote: str = None,
        custom: bool = None,
        fallback: str = None,
        id: str = None,
        impact: str = None,
        legal_basis: str = None,
        pack: str = None,
        practice_reference: str = None,
        problem: str = None,
        revision_text: str = None,
        risk_level: str = None,
        rule_name: str = None,
        source: str = None,
        suggestion: str = None,
        tier: str = None,
    ):
        self.builtin = builtin
        self.check_type = check_type
        self.clause_location = clause_location
        self.clause_quote = clause_quote
        self.custom = custom
        self.fallback = fallback
        self.id = id
        self.impact = impact
        self.legal_basis = legal_basis
        self.pack = pack
        self.practice_reference = practice_reference
        self.problem = problem
        self.revision_text = revision_text
        self.risk_level = risk_level
        self.rule_name = rule_name
        self.source = source
        self.suggestion = suggestion
        self.tier = tier

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.builtin is not None:
            result['builtin'] = self.builtin
        if self.check_type is not None:
            result['check_type'] = self.check_type
        if self.clause_location is not None:
            result['clause_location'] = self.clause_location
        if self.clause_quote is not None:
            result['clause_quote'] = self.clause_quote
        if self.custom is not None:
            result['custom'] = self.custom
        if self.fallback is not None:
            result['fallback'] = self.fallback
        if self.id is not None:
            result['id'] = self.id
        if self.impact is not None:
            result['impact'] = self.impact
        if self.legal_basis is not None:
            result['legal_basis'] = self.legal_basis
        if self.pack is not None:
            result['pack'] = self.pack
        if self.practice_reference is not None:
            result['practice_reference'] = self.practice_reference
        if self.problem is not None:
            result['problem'] = self.problem
        if self.revision_text is not None:
            result['revision_text'] = self.revision_text
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.rule_name is not None:
            result['rule_name'] = self.rule_name
        if self.source is not None:
            result['source'] = self.source
        if self.suggestion is not None:
            result['suggestion'] = self.suggestion
        if self.tier is not None:
            result['tier'] = self.tier
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('builtin') is not None:
            self.builtin = m.get('builtin')
        if m.get('check_type') is not None:
            self.check_type = m.get('check_type')
        if m.get('clause_location') is not None:
            self.clause_location = m.get('clause_location')
        if m.get('clause_quote') is not None:
            self.clause_quote = m.get('clause_quote')
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('fallback') is not None:
            self.fallback = m.get('fallback')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('impact') is not None:
            self.impact = m.get('impact')
        if m.get('legal_basis') is not None:
            self.legal_basis = m.get('legal_basis')
        if m.get('pack') is not None:
            self.pack = m.get('pack')
        if m.get('practice_reference') is not None:
            self.practice_reference = m.get('practice_reference')
        if m.get('problem') is not None:
            self.problem = m.get('problem')
        if m.get('revision_text') is not None:
            self.revision_text = m.get('revision_text')
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('rule_name') is not None:
            self.rule_name = m.get('rule_name')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('suggestion') is not None:
            self.suggestion = m.get('suggestion')
        if m.get('tier') is not None:
            self.tier = m.get('tier')
        return self


class GetContractReviewResultsResponseBodyDataReportSummary(TeaModel):
    def __init__(
        self,
        contract_type: str = None,
        cross_clause_count: int = None,
        deterministic_count: int = None,
        formal_hint_count: int = None,
        hard_issue_count: int = None,
        high: int = None,
        issue_count: int = None,
        low: int = None,
        medium: int = None,
        missing_clause_count: int = None,
        overall_risk_level: str = None,
        risk_issue_count: int = None,
        scale: str = None,
        standpoint: str = None,
    ):
        self.contract_type = contract_type
        self.cross_clause_count = cross_clause_count
        self.deterministic_count = deterministic_count
        self.formal_hint_count = formal_hint_count
        self.hard_issue_count = hard_issue_count
        self.high = high
        self.issue_count = issue_count
        self.low = low
        self.medium = medium
        self.missing_clause_count = missing_clause_count
        self.overall_risk_level = overall_risk_level
        self.risk_issue_count = risk_issue_count
        self.scale = scale
        self.standpoint = standpoint

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_type is not None:
            result['contract_type'] = self.contract_type
        if self.cross_clause_count is not None:
            result['cross_clause_count'] = self.cross_clause_count
        if self.deterministic_count is not None:
            result['deterministic_count'] = self.deterministic_count
        if self.formal_hint_count is not None:
            result['formal_hint_count'] = self.formal_hint_count
        if self.hard_issue_count is not None:
            result['hard_issue_count'] = self.hard_issue_count
        if self.high is not None:
            result['high'] = self.high
        if self.issue_count is not None:
            result['issue_count'] = self.issue_count
        if self.low is not None:
            result['low'] = self.low
        if self.medium is not None:
            result['medium'] = self.medium
        if self.missing_clause_count is not None:
            result['missing_clause_count'] = self.missing_clause_count
        if self.overall_risk_level is not None:
            result['overall_risk_level'] = self.overall_risk_level
        if self.risk_issue_count is not None:
            result['risk_issue_count'] = self.risk_issue_count
        if self.scale is not None:
            result['scale'] = self.scale
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contract_type') is not None:
            self.contract_type = m.get('contract_type')
        if m.get('cross_clause_count') is not None:
            self.cross_clause_count = m.get('cross_clause_count')
        if m.get('deterministic_count') is not None:
            self.deterministic_count = m.get('deterministic_count')
        if m.get('formal_hint_count') is not None:
            self.formal_hint_count = m.get('formal_hint_count')
        if m.get('hard_issue_count') is not None:
            self.hard_issue_count = m.get('hard_issue_count')
        if m.get('high') is not None:
            self.high = m.get('high')
        if m.get('issue_count') is not None:
            self.issue_count = m.get('issue_count')
        if m.get('low') is not None:
            self.low = m.get('low')
        if m.get('medium') is not None:
            self.medium = m.get('medium')
        if m.get('missing_clause_count') is not None:
            self.missing_clause_count = m.get('missing_clause_count')
        if m.get('overall_risk_level') is not None:
            self.overall_risk_level = m.get('overall_risk_level')
        if m.get('risk_issue_count') is not None:
            self.risk_issue_count = m.get('risk_issue_count')
        if m.get('scale') is not None:
            self.scale = m.get('scale')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class GetContractReviewResultsResponseBodyDataReport(TeaModel):
    def __init__(
        self,
        all_issues: List[GetContractReviewResultsResponseBodyDataReportAllIssues] = None,
        conclusion: str = None,
        cross_clause_findings: List[str] = None,
        deterministic_findings: List[str] = None,
        file_name: str = None,
        generated_at: str = None,
        missing_clauses: List[str] = None,
        review_id: str = None,
        risk_issues: List[str] = None,
        summary: GetContractReviewResultsResponseBodyDataReportSummary = None,
        version: str = None,
    ):
        self.all_issues = all_issues
        self.conclusion = conclusion
        self.cross_clause_findings = cross_clause_findings
        self.deterministic_findings = deterministic_findings
        self.file_name = file_name
        self.generated_at = generated_at
        self.missing_clauses = missing_clauses
        self.review_id = review_id
        self.risk_issues = risk_issues
        self.summary = summary
        self.version = version

    def validate(self):
        if self.all_issues:
            for k in self.all_issues:
                if k:
                    k.validate()
        if self.summary:
            self.summary.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['all_issues'] = []
        if self.all_issues is not None:
            for k in self.all_issues:
                result['all_issues'].append(k.to_map() if k else None)
        if self.conclusion is not None:
            result['conclusion'] = self.conclusion
        if self.cross_clause_findings is not None:
            result['cross_clause_findings'] = self.cross_clause_findings
        if self.deterministic_findings is not None:
            result['deterministic_findings'] = self.deterministic_findings
        if self.file_name is not None:
            result['file_name'] = self.file_name
        if self.generated_at is not None:
            result['generated_at'] = self.generated_at
        if self.missing_clauses is not None:
            result['missing_clauses'] = self.missing_clauses
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.risk_issues is not None:
            result['risk_issues'] = self.risk_issues
        if self.summary is not None:
            result['summary'] = self.summary.to_map()
        if self.version is not None:
            result['version'] = self.version
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.all_issues = []
        if m.get('all_issues') is not None:
            for k in m.get('all_issues'):
                temp_model = GetContractReviewResultsResponseBodyDataReportAllIssues()
                self.all_issues.append(temp_model.from_map(k))
        if m.get('conclusion') is not None:
            self.conclusion = m.get('conclusion')
        if m.get('cross_clause_findings') is not None:
            self.cross_clause_findings = m.get('cross_clause_findings')
        if m.get('deterministic_findings') is not None:
            self.deterministic_findings = m.get('deterministic_findings')
        if m.get('file_name') is not None:
            self.file_name = m.get('file_name')
        if m.get('generated_at') is not None:
            self.generated_at = m.get('generated_at')
        if m.get('missing_clauses') is not None:
            self.missing_clauses = m.get('missing_clauses')
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('risk_issues') is not None:
            self.risk_issues = m.get('risk_issues')
        if m.get('summary') is not None:
            temp_model = GetContractReviewResultsResponseBodyDataReportSummary()
            self.summary = temp_model.from_map(m['summary'])
        if m.get('version') is not None:
            self.version = m.get('version')
        return self


class GetContractReviewResultsResponseBodyDataRiskCounts(TeaModel):
    def __init__(
        self,
        high: int = None,
        low: int = None,
        medium: int = None,
    ):
        self.high = high
        self.low = low
        self.medium = medium

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.high is not None:
            result['high'] = self.high
        if self.low is not None:
            result['low'] = self.low
        if self.medium is not None:
            result['medium'] = self.medium
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('high') is not None:
            self.high = m.get('high')
        if m.get('low') is not None:
            self.low = m.get('low')
        if m.get('medium') is not None:
            self.medium = m.get('medium')
        return self


class GetContractReviewResultsResponseBodyData(TeaModel):
    def __init__(
        self,
        annotated_export_url: str = None,
        message: str = None,
        report: GetContractReviewResultsResponseBodyDataReport = None,
        report_export_url: str = None,
        review_id: str = None,
        risk_counts: GetContractReviewResultsResponseBodyDataRiskCounts = None,
        status: str = None,
        total_risks: int = None,
        weboffice_url: str = None,
    ):
        self.annotated_export_url = annotated_export_url
        self.message = message
        self.report = report
        self.report_export_url = report_export_url
        self.review_id = review_id
        self.risk_counts = risk_counts
        self.status = status
        self.total_risks = total_risks
        self.weboffice_url = weboffice_url

    def validate(self):
        if self.report:
            self.report.validate()
        if self.risk_counts:
            self.risk_counts.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.annotated_export_url is not None:
            result['annotated_export_url'] = self.annotated_export_url
        if self.message is not None:
            result['message'] = self.message
        if self.report is not None:
            result['report'] = self.report.to_map()
        if self.report_export_url is not None:
            result['report_export_url'] = self.report_export_url
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.risk_counts is not None:
            result['risk_counts'] = self.risk_counts.to_map()
        if self.status is not None:
            result['status'] = self.status
        if self.total_risks is not None:
            result['total_risks'] = self.total_risks
        if self.weboffice_url is not None:
            result['weboffice_url'] = self.weboffice_url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('annotated_export_url') is not None:
            self.annotated_export_url = m.get('annotated_export_url')
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('report') is not None:
            temp_model = GetContractReviewResultsResponseBodyDataReport()
            self.report = temp_model.from_map(m['report'])
        if m.get('report_export_url') is not None:
            self.report_export_url = m.get('report_export_url')
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('risk_counts') is not None:
            temp_model = GetContractReviewResultsResponseBodyDataRiskCounts()
            self.risk_counts = temp_model.from_map(m['risk_counts'])
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('total_risks') is not None:
            self.total_risks = m.get('total_risks')
        if m.get('weboffice_url') is not None:
            self.weboffice_url = m.get('weboffice_url')
        return self


class GetContractReviewResultsResponseBody(TeaModel):
    def __init__(
        self,
        data: GetContractReviewResultsResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = GetContractReviewResultsResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class GetContractReviewResultsResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetContractReviewResultsResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetContractReviewResultsResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetContractReviewStatusHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetContractReviewStatusRequest(TeaModel):
    def __init__(
        self,
        review_id: str = None,
        session_id: str = None,
    ):
        self.review_id = review_id
        # This parameter is required.
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.session_id is not None:
            result['session_id'] = self.session_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('session_id') is not None:
            self.session_id = m.get('session_id')
        return self


class GetContractReviewStatusResponseBodyDataRiskCounts(TeaModel):
    def __init__(
        self,
        high: int = None,
        low: int = None,
        medium: int = None,
    ):
        self.high = high
        self.low = low
        self.medium = medium

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.high is not None:
            result['high'] = self.high
        if self.low is not None:
            result['low'] = self.low
        if self.medium is not None:
            result['medium'] = self.medium
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('high') is not None:
            self.high = m.get('high')
        if m.get('low') is not None:
            self.low = m.get('low')
        if m.get('medium') is not None:
            self.medium = m.get('medium')
        return self


class GetContractReviewStatusResponseBodyDataTopRisks(TeaModel):
    def __init__(
        self,
        level: str = None,
        suggestion: str = None,
        title: str = None,
    ):
        self.level = level
        self.suggestion = suggestion
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.level is not None:
            result['level'] = self.level
        if self.suggestion is not None:
            result['suggestion'] = self.suggestion
        if self.title is not None:
            result['title'] = self.title
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('level') is not None:
            self.level = m.get('level')
        if m.get('suggestion') is not None:
            self.suggestion = m.get('suggestion')
        if m.get('title') is not None:
            self.title = m.get('title')
        return self


class GetContractReviewStatusResponseBodyData(TeaModel):
    def __init__(
        self,
        message: str = None,
        progress_pct: int = None,
        review_id: str = None,
        risk_counts: GetContractReviewStatusResponseBodyDataRiskCounts = None,
        status: str = None,
        top_risks: List[GetContractReviewStatusResponseBodyDataTopRisks] = None,
        weboffice_url: str = None,
    ):
        self.message = message
        self.progress_pct = progress_pct
        self.review_id = review_id
        self.risk_counts = risk_counts
        self.status = status
        self.top_risks = top_risks
        self.weboffice_url = weboffice_url

    def validate(self):
        if self.risk_counts:
            self.risk_counts.validate()
        if self.top_risks:
            for k in self.top_risks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.message is not None:
            result['message'] = self.message
        if self.progress_pct is not None:
            result['progress_pct'] = self.progress_pct
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.risk_counts is not None:
            result['risk_counts'] = self.risk_counts.to_map()
        if self.status is not None:
            result['status'] = self.status
        result['top_risks'] = []
        if self.top_risks is not None:
            for k in self.top_risks:
                result['top_risks'].append(k.to_map() if k else None)
        if self.weboffice_url is not None:
            result['weboffice_url'] = self.weboffice_url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('progress_pct') is not None:
            self.progress_pct = m.get('progress_pct')
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('risk_counts') is not None:
            temp_model = GetContractReviewStatusResponseBodyDataRiskCounts()
            self.risk_counts = temp_model.from_map(m['risk_counts'])
        if m.get('status') is not None:
            self.status = m.get('status')
        self.top_risks = []
        if m.get('top_risks') is not None:
            for k in m.get('top_risks'):
                temp_model = GetContractReviewStatusResponseBodyDataTopRisks()
                self.top_risks.append(temp_model.from_map(k))
        if m.get('weboffice_url') is not None:
            self.weboffice_url = m.get('weboffice_url')
        return self


class GetContractReviewStatusResponseBody(TeaModel):
    def __init__(
        self,
        data: GetContractReviewStatusResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = GetContractReviewStatusResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class GetContractReviewStatusResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetContractReviewStatusResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetContractReviewStatusResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetContractSubjectRiskResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetContractSubjectRiskResultRequest(TeaModel):
    def __init__(
        self,
        review_type: str = None,
        task_id: str = None,
    ):
        self.review_type = review_type
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_type is not None:
            result['reviewType'] = self.review_type
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('reviewType') is not None:
            self.review_type = m.get('reviewType')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectBaseInfoResponseIndustryAll(TeaModel):
    def __init__(
        self,
        category: str = None,
        category_big: str = None,
        category_code_first: str = None,
        category_code_fourth: str = None,
        category_code_second: str = None,
        category_code_third: str = None,
        category_middle: str = None,
        category_small: str = None,
    ):
        self.category = category
        self.category_big = category_big
        self.category_code_first = category_code_first
        self.category_code_fourth = category_code_fourth
        self.category_code_second = category_code_second
        self.category_code_third = category_code_third
        self.category_middle = category_middle
        self.category_small = category_small

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.category is not None:
            result['category'] = self.category
        if self.category_big is not None:
            result['categoryBig'] = self.category_big
        if self.category_code_first is not None:
            result['categoryCodeFirst'] = self.category_code_first
        if self.category_code_fourth is not None:
            result['categoryCodeFourth'] = self.category_code_fourth
        if self.category_code_second is not None:
            result['categoryCodeSecond'] = self.category_code_second
        if self.category_code_third is not None:
            result['categoryCodeThird'] = self.category_code_third
        if self.category_middle is not None:
            result['categoryMiddle'] = self.category_middle
        if self.category_small is not None:
            result['categorySmall'] = self.category_small
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('category') is not None:
            self.category = m.get('category')
        if m.get('categoryBig') is not None:
            self.category_big = m.get('categoryBig')
        if m.get('categoryCodeFirst') is not None:
            self.category_code_first = m.get('categoryCodeFirst')
        if m.get('categoryCodeFourth') is not None:
            self.category_code_fourth = m.get('categoryCodeFourth')
        if m.get('categoryCodeSecond') is not None:
            self.category_code_second = m.get('categoryCodeSecond')
        if m.get('categoryCodeThird') is not None:
            self.category_code_third = m.get('categoryCodeThird')
        if m.get('categoryMiddle') is not None:
            self.category_middle = m.get('categoryMiddle')
        if m.get('categorySmall') is not None:
            self.category_small = m.get('categorySmall')
        return self


class GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectBaseInfoResponse(TeaModel):
    def __init__(
        self,
        above_scale: str = None,
        actual_capital: str = None,
        actual_capital_currency: str = None,
        alias: str = None,
        approved_time: int = None,
        base: str = None,
        ben_number: str = None,
        bond_name: str = None,
        bond_num: str = None,
        bond_type: str = None,
        business_scope: str = None,
        cancel_date: int = None,
        cancel_reason: str = None,
        city: str = None,
        company_org_type: str = None,
        credit_code: str = None,
        district: str = None,
        district_code: str = None,
        economic_function_zone_1: str = None,
        economic_function_zone_2: str = None,
        email: str = None,
        email_list: str = None,
        establish_time: int = None,
        from_time: int = None,
        history_name_list: List[str] = None,
        history_names: str = None,
        id: int = None,
        industry: str = None,
        industry_all: GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectBaseInfoResponseIndustryAll = None,
        is_micro_ent: int = None,
        legal_person_name: str = None,
        name: str = None,
        number_source: str = None,
        number_type: str = None,
        org_number: str = None,
        percentile_score: int = None,
        phone_number: str = None,
        property_3: str = None,
        reg_capital: str = None,
        reg_capital_currency: str = None,
        reg_institute: str = None,
        reg_location: str = None,
        reg_location_half_width: str = None,
        reg_number: str = None,
        reg_status: str = None,
        revoke_date: int = None,
        revoke_reason: str = None,
        social_staff_num: int = None,
        staff_num_range: str = None,
        tags: str = None,
        tax_number: str = None,
        to_time: int = None,
        type: int = None,
        update_times: int = None,
        used_bond_name: str = None,
        website_list: str = None,
    ):
        self.above_scale = above_scale
        self.actual_capital = actual_capital
        self.actual_capital_currency = actual_capital_currency
        self.alias = alias
        self.approved_time = approved_time
        self.base = base
        self.ben_number = ben_number
        self.bond_name = bond_name
        self.bond_num = bond_num
        self.bond_type = bond_type
        self.business_scope = business_scope
        self.cancel_date = cancel_date
        self.cancel_reason = cancel_reason
        self.city = city
        self.company_org_type = company_org_type
        self.credit_code = credit_code
        self.district = district
        self.district_code = district_code
        self.economic_function_zone_1 = economic_function_zone_1
        self.economic_function_zone_2 = economic_function_zone_2
        self.email = email
        self.email_list = email_list
        self.establish_time = establish_time
        self.from_time = from_time
        self.history_name_list = history_name_list
        self.history_names = history_names
        self.id = id
        self.industry = industry
        self.industry_all = industry_all
        self.is_micro_ent = is_micro_ent
        self.legal_person_name = legal_person_name
        self.name = name
        self.number_source = number_source
        self.number_type = number_type
        self.org_number = org_number
        self.percentile_score = percentile_score
        self.phone_number = phone_number
        self.property_3 = property_3
        self.reg_capital = reg_capital
        self.reg_capital_currency = reg_capital_currency
        self.reg_institute = reg_institute
        self.reg_location = reg_location
        self.reg_location_half_width = reg_location_half_width
        self.reg_number = reg_number
        self.reg_status = reg_status
        self.revoke_date = revoke_date
        self.revoke_reason = revoke_reason
        self.social_staff_num = social_staff_num
        self.staff_num_range = staff_num_range
        self.tags = tags
        self.tax_number = tax_number
        self.to_time = to_time
        self.type = type
        self.update_times = update_times
        self.used_bond_name = used_bond_name
        self.website_list = website_list

    def validate(self):
        if self.industry_all:
            self.industry_all.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.above_scale is not None:
            result['aboveScale'] = self.above_scale
        if self.actual_capital is not None:
            result['actualCapital'] = self.actual_capital
        if self.actual_capital_currency is not None:
            result['actualCapitalCurrency'] = self.actual_capital_currency
        if self.alias is not None:
            result['alias'] = self.alias
        if self.approved_time is not None:
            result['approvedTime'] = self.approved_time
        if self.base is not None:
            result['base'] = self.base
        if self.ben_number is not None:
            result['benNumber'] = self.ben_number
        if self.bond_name is not None:
            result['bondName'] = self.bond_name
        if self.bond_num is not None:
            result['bondNum'] = self.bond_num
        if self.bond_type is not None:
            result['bondType'] = self.bond_type
        if self.business_scope is not None:
            result['businessScope'] = self.business_scope
        if self.cancel_date is not None:
            result['cancelDate'] = self.cancel_date
        if self.cancel_reason is not None:
            result['cancelReason'] = self.cancel_reason
        if self.city is not None:
            result['city'] = self.city
        if self.company_org_type is not None:
            result['companyOrgType'] = self.company_org_type
        if self.credit_code is not None:
            result['creditCode'] = self.credit_code
        if self.district is not None:
            result['district'] = self.district
        if self.district_code is not None:
            result['districtCode'] = self.district_code
        if self.economic_function_zone_1 is not None:
            result['economicFunctionZone1'] = self.economic_function_zone_1
        if self.economic_function_zone_2 is not None:
            result['economicFunctionZone2'] = self.economic_function_zone_2
        if self.email is not None:
            result['email'] = self.email
        if self.email_list is not None:
            result['emailList'] = self.email_list
        if self.establish_time is not None:
            result['establishTime'] = self.establish_time
        if self.from_time is not None:
            result['fromTime'] = self.from_time
        if self.history_name_list is not None:
            result['historyNameList'] = self.history_name_list
        if self.history_names is not None:
            result['historyNames'] = self.history_names
        if self.id is not None:
            result['id'] = self.id
        if self.industry is not None:
            result['industry'] = self.industry
        if self.industry_all is not None:
            result['industryAll'] = self.industry_all.to_map()
        if self.is_micro_ent is not None:
            result['isMicroEnt'] = self.is_micro_ent
        if self.legal_person_name is not None:
            result['legalPersonName'] = self.legal_person_name
        if self.name is not None:
            result['name'] = self.name
        if self.number_source is not None:
            result['numberSource'] = self.number_source
        if self.number_type is not None:
            result['numberType'] = self.number_type
        if self.org_number is not None:
            result['orgNumber'] = self.org_number
        if self.percentile_score is not None:
            result['percentileScore'] = self.percentile_score
        if self.phone_number is not None:
            result['phoneNumber'] = self.phone_number
        if self.property_3 is not None:
            result['property3'] = self.property_3
        if self.reg_capital is not None:
            result['regCapital'] = self.reg_capital
        if self.reg_capital_currency is not None:
            result['regCapitalCurrency'] = self.reg_capital_currency
        if self.reg_institute is not None:
            result['regInstitute'] = self.reg_institute
        if self.reg_location is not None:
            result['regLocation'] = self.reg_location
        if self.reg_location_half_width is not None:
            result['regLocationHalfWidth'] = self.reg_location_half_width
        if self.reg_number is not None:
            result['regNumber'] = self.reg_number
        if self.reg_status is not None:
            result['regStatus'] = self.reg_status
        if self.revoke_date is not None:
            result['revokeDate'] = self.revoke_date
        if self.revoke_reason is not None:
            result['revokeReason'] = self.revoke_reason
        if self.social_staff_num is not None:
            result['socialStaffNum'] = self.social_staff_num
        if self.staff_num_range is not None:
            result['staffNumRange'] = self.staff_num_range
        if self.tags is not None:
            result['tags'] = self.tags
        if self.tax_number is not None:
            result['taxNumber'] = self.tax_number
        if self.to_time is not None:
            result['toTime'] = self.to_time
        if self.type is not None:
            result['type'] = self.type
        if self.update_times is not None:
            result['updateTimes'] = self.update_times
        if self.used_bond_name is not None:
            result['usedBondName'] = self.used_bond_name
        if self.website_list is not None:
            result['websiteList'] = self.website_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aboveScale') is not None:
            self.above_scale = m.get('aboveScale')
        if m.get('actualCapital') is not None:
            self.actual_capital = m.get('actualCapital')
        if m.get('actualCapitalCurrency') is not None:
            self.actual_capital_currency = m.get('actualCapitalCurrency')
        if m.get('alias') is not None:
            self.alias = m.get('alias')
        if m.get('approvedTime') is not None:
            self.approved_time = m.get('approvedTime')
        if m.get('base') is not None:
            self.base = m.get('base')
        if m.get('benNumber') is not None:
            self.ben_number = m.get('benNumber')
        if m.get('bondName') is not None:
            self.bond_name = m.get('bondName')
        if m.get('bondNum') is not None:
            self.bond_num = m.get('bondNum')
        if m.get('bondType') is not None:
            self.bond_type = m.get('bondType')
        if m.get('businessScope') is not None:
            self.business_scope = m.get('businessScope')
        if m.get('cancelDate') is not None:
            self.cancel_date = m.get('cancelDate')
        if m.get('cancelReason') is not None:
            self.cancel_reason = m.get('cancelReason')
        if m.get('city') is not None:
            self.city = m.get('city')
        if m.get('companyOrgType') is not None:
            self.company_org_type = m.get('companyOrgType')
        if m.get('creditCode') is not None:
            self.credit_code = m.get('creditCode')
        if m.get('district') is not None:
            self.district = m.get('district')
        if m.get('districtCode') is not None:
            self.district_code = m.get('districtCode')
        if m.get('economicFunctionZone1') is not None:
            self.economic_function_zone_1 = m.get('economicFunctionZone1')
        if m.get('economicFunctionZone2') is not None:
            self.economic_function_zone_2 = m.get('economicFunctionZone2')
        if m.get('email') is not None:
            self.email = m.get('email')
        if m.get('emailList') is not None:
            self.email_list = m.get('emailList')
        if m.get('establishTime') is not None:
            self.establish_time = m.get('establishTime')
        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')
        if m.get('historyNameList') is not None:
            self.history_name_list = m.get('historyNameList')
        if m.get('historyNames') is not None:
            self.history_names = m.get('historyNames')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('industry') is not None:
            self.industry = m.get('industry')
        if m.get('industryAll') is not None:
            temp_model = GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectBaseInfoResponseIndustryAll()
            self.industry_all = temp_model.from_map(m['industryAll'])
        if m.get('isMicroEnt') is not None:
            self.is_micro_ent = m.get('isMicroEnt')
        if m.get('legalPersonName') is not None:
            self.legal_person_name = m.get('legalPersonName')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('numberSource') is not None:
            self.number_source = m.get('numberSource')
        if m.get('numberType') is not None:
            self.number_type = m.get('numberType')
        if m.get('orgNumber') is not None:
            self.org_number = m.get('orgNumber')
        if m.get('percentileScore') is not None:
            self.percentile_score = m.get('percentileScore')
        if m.get('phoneNumber') is not None:
            self.phone_number = m.get('phoneNumber')
        if m.get('property3') is not None:
            self.property_3 = m.get('property3')
        if m.get('regCapital') is not None:
            self.reg_capital = m.get('regCapital')
        if m.get('regCapitalCurrency') is not None:
            self.reg_capital_currency = m.get('regCapitalCurrency')
        if m.get('regInstitute') is not None:
            self.reg_institute = m.get('regInstitute')
        if m.get('regLocation') is not None:
            self.reg_location = m.get('regLocation')
        if m.get('regLocationHalfWidth') is not None:
            self.reg_location_half_width = m.get('regLocationHalfWidth')
        if m.get('regNumber') is not None:
            self.reg_number = m.get('regNumber')
        if m.get('regStatus') is not None:
            self.reg_status = m.get('regStatus')
        if m.get('revokeDate') is not None:
            self.revoke_date = m.get('revokeDate')
        if m.get('revokeReason') is not None:
            self.revoke_reason = m.get('revokeReason')
        if m.get('socialStaffNum') is not None:
            self.social_staff_num = m.get('socialStaffNum')
        if m.get('staffNumRange') is not None:
            self.staff_num_range = m.get('staffNumRange')
        if m.get('tags') is not None:
            self.tags = m.get('tags')
        if m.get('taxNumber') is not None:
            self.tax_number = m.get('taxNumber')
        if m.get('toTime') is not None:
            self.to_time = m.get('toTime')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('updateTimes') is not None:
            self.update_times = m.get('updateTimes')
        if m.get('usedBondName') is not None:
            self.used_bond_name = m.get('usedBondName')
        if m.get('websiteList') is not None:
            self.website_list = m.get('websiteList')
        return self


class GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectRiskListResponse(TeaModel):
    def __init__(
        self,
        is_subject_exist: bool = None,
        risk_types: List[str] = None,
        risks: Dict[str, Any] = None,
        total_risk_number: int = None,
    ):
        self.is_subject_exist = is_subject_exist
        self.risk_types = risk_types
        self.risks = risks
        self.total_risk_number = total_risk_number

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.is_subject_exist is not None:
            result['isSubjectExist'] = self.is_subject_exist
        if self.risk_types is not None:
            result['riskTypes'] = self.risk_types
        if self.risks is not None:
            result['risks'] = self.risks
        if self.total_risk_number is not None:
            result['totalRiskNumber'] = self.total_risk_number
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('isSubjectExist') is not None:
            self.is_subject_exist = m.get('isSubjectExist')
        if m.get('riskTypes') is not None:
            self.risk_types = m.get('riskTypes')
        if m.get('risks') is not None:
            self.risks = m.get('risks')
        if m.get('totalRiskNumber') is not None:
            self.total_risk_number = m.get('totalRiskNumber')
        return self


class GetContractSubjectRiskResultResponseBodySubjectRiskResponses(TeaModel):
    def __init__(
        self,
        subject_base_info_response: GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectBaseInfoResponse = None,
        subject_name: str = None,
        subject_risk_list_response: GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectRiskListResponse = None,
    ):
        self.subject_base_info_response = subject_base_info_response
        self.subject_name = subject_name
        self.subject_risk_list_response = subject_risk_list_response

    def validate(self):
        if self.subject_base_info_response:
            self.subject_base_info_response.validate()
        if self.subject_risk_list_response:
            self.subject_risk_list_response.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.subject_base_info_response is not None:
            result['subjectBaseInfoResponse'] = self.subject_base_info_response.to_map()
        if self.subject_name is not None:
            result['subjectName'] = self.subject_name
        if self.subject_risk_list_response is not None:
            result['subjectRiskListResponse'] = self.subject_risk_list_response.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('subjectBaseInfoResponse') is not None:
            temp_model = GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectBaseInfoResponse()
            self.subject_base_info_response = temp_model.from_map(m['subjectBaseInfoResponse'])
        if m.get('subjectName') is not None:
            self.subject_name = m.get('subjectName')
        if m.get('subjectRiskListResponse') is not None:
            temp_model = GetContractSubjectRiskResultResponseBodySubjectRiskResponsesSubjectRiskListResponse()
            self.subject_risk_list_response = temp_model.from_map(m['subjectRiskListResponse'])
        return self


class GetContractSubjectRiskResultResponseBody(TeaModel):
    def __init__(
        self,
        subject_risk_responses: List[GetContractSubjectRiskResultResponseBodySubjectRiskResponses] = None,
        success: bool = None,
    ):
        self.subject_risk_responses = subject_risk_responses
        self.success = success

    def validate(self):
        if self.subject_risk_responses:
            for k in self.subject_risk_responses:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['subjectRiskResponses'] = []
        if self.subject_risk_responses is not None:
            for k in self.subject_risk_responses:
                result['subjectRiskResponses'].append(k.to_map() if k else None)
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.subject_risk_responses = []
        if m.get('subjectRiskResponses') is not None:
            for k in m.get('subjectRiskResponses'):
                temp_model = GetContractSubjectRiskResultResponseBodySubjectRiskResponses()
                self.subject_risk_responses.append(temp_model.from_map(k))
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class GetContractSubjectRiskResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetContractSubjectRiskResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetContractSubjectRiskResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetFileDownloadUrlHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetFileDownloadUrlRequest(TeaModel):
    def __init__(
        self,
        biz_flow_id: str = None,
        file_id: str = None,
        request_id: str = None,
        sign_flow_id: str = None,
    ):
        self.biz_flow_id = biz_flow_id
        self.file_id = file_id
        self.request_id = request_id
        self.sign_flow_id = sign_flow_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.sign_flow_id is not None:
            result['signFlowId'] = self.sign_flow_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('signFlowId') is not None:
            self.sign_flow_id = m.get('signFlowId')
        return self


class GetFileDownloadUrlResponseBodyResultDataAttachment(TeaModel):
    def __init__(
        self,
        download_url: str = None,
        file_id: str = None,
        file_name: str = None,
        file_status: str = None,
        url_expire_time: int = None,
    ):
        self.download_url = download_url
        self.file_id = file_id
        self.file_name = file_name
        self.file_status = file_status
        self.url_expire_time = url_expire_time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.download_url is not None:
            result['downloadUrl'] = self.download_url
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_status is not None:
            result['fileStatus'] = self.file_status
        if self.url_expire_time is not None:
            result['urlExpireTime'] = self.url_expire_time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('downloadUrl') is not None:
            self.download_url = m.get('downloadUrl')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileStatus') is not None:
            self.file_status = m.get('fileStatus')
        if m.get('urlExpireTime') is not None:
            self.url_expire_time = m.get('urlExpireTime')
        return self


class GetFileDownloadUrlResponseBodyResultDataSignDocs(TeaModel):
    def __init__(
        self,
        download_url: str = None,
        file_id: str = None,
        file_name: str = None,
        file_status: str = None,
        url_expire_time: int = None,
    ):
        self.download_url = download_url
        self.file_id = file_id
        self.file_name = file_name
        self.file_status = file_status
        self.url_expire_time = url_expire_time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.download_url is not None:
            result['downloadUrl'] = self.download_url
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_status is not None:
            result['fileStatus'] = self.file_status
        if self.url_expire_time is not None:
            result['urlExpireTime'] = self.url_expire_time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('downloadUrl') is not None:
            self.download_url = m.get('downloadUrl')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileStatus') is not None:
            self.file_status = m.get('fileStatus')
        if m.get('urlExpireTime') is not None:
            self.url_expire_time = m.get('urlExpireTime')
        return self


class GetFileDownloadUrlResponseBodyResultData(TeaModel):
    def __init__(
        self,
        attachment: List[GetFileDownloadUrlResponseBodyResultDataAttachment] = None,
        sign_docs: List[GetFileDownloadUrlResponseBodyResultDataSignDocs] = None,
        sign_flow_id: str = None,
    ):
        self.attachment = attachment
        self.sign_docs = sign_docs
        self.sign_flow_id = sign_flow_id

    def validate(self):
        if self.attachment:
            for k in self.attachment:
                if k:
                    k.validate()
        if self.sign_docs:
            for k in self.sign_docs:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['attachment'] = []
        if self.attachment is not None:
            for k in self.attachment:
                result['attachment'].append(k.to_map() if k else None)
        result['signDocs'] = []
        if self.sign_docs is not None:
            for k in self.sign_docs:
                result['signDocs'].append(k.to_map() if k else None)
        if self.sign_flow_id is not None:
            result['signFlowId'] = self.sign_flow_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attachment = []
        if m.get('attachment') is not None:
            for k in m.get('attachment'):
                temp_model = GetFileDownloadUrlResponseBodyResultDataAttachment()
                self.attachment.append(temp_model.from_map(k))
        self.sign_docs = []
        if m.get('signDocs') is not None:
            for k in m.get('signDocs'):
                temp_model = GetFileDownloadUrlResponseBodyResultDataSignDocs()
                self.sign_docs.append(temp_model.from_map(k))
        if m.get('signFlowId') is not None:
            self.sign_flow_id = m.get('signFlowId')
        return self


class GetFileDownloadUrlResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: GetFileDownloadUrlResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = GetFileDownloadUrlResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class GetFileDownloadUrlResponseBody(TeaModel):
    def __init__(
        self,
        result: GetFileDownloadUrlResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetFileDownloadUrlResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class GetFileDownloadUrlResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetFileDownloadUrlResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetFileDownloadUrlResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetReviewChecklistHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class GetReviewChecklistRequest(TeaModel):
    def __init__(self):
        pass

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        return self


class GetReviewChecklistResponseBodyDataChecklistRulesItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class GetReviewChecklistResponseBodyDataChecklistRules(TeaModel):
    def __init__(
        self,
        custom: bool = None,
        description: str = None,
        id: str = None,
        items: List[GetReviewChecklistResponseBodyDataChecklistRulesItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.custom = custom
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.custom is not None:
            result['custom'] = self.custom
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = GetReviewChecklistResponseBodyDataChecklistRulesItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class GetReviewChecklistResponseBodyDataChecklist(TeaModel):
    def __init__(
        self,
        created_at: str = None,
        id: str = None,
        name: str = None,
        rules: List[GetReviewChecklistResponseBodyDataChecklistRules] = None,
        updated_at: str = None,
        version: int = None,
    ):
        self.created_at = created_at
        self.id = id
        self.name = name
        self.rules = rules
        self.updated_at = updated_at
        self.version = version

    def validate(self):
        if self.rules:
            for k in self.rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.created_at is not None:
            result['created_at'] = self.created_at
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        result['rules'] = []
        if self.rules is not None:
            for k in self.rules:
                result['rules'].append(k.to_map() if k else None)
        if self.updated_at is not None:
            result['updated_at'] = self.updated_at
        if self.version is not None:
            result['version'] = self.version
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('created_at') is not None:
            self.created_at = m.get('created_at')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.rules = []
        if m.get('rules') is not None:
            for k in m.get('rules'):
                temp_model = GetReviewChecklistResponseBodyDataChecklistRules()
                self.rules.append(temp_model.from_map(k))
        if m.get('updated_at') is not None:
            self.updated_at = m.get('updated_at')
        if m.get('version') is not None:
            self.version = m.get('version')
        return self


class GetReviewChecklistResponseBodyData(TeaModel):
    def __init__(
        self,
        checklist: GetReviewChecklistResponseBodyDataChecklist = None,
    ):
        self.checklist = checklist

    def validate(self):
        if self.checklist:
            self.checklist.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.checklist is not None:
            result['checklist'] = self.checklist.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('checklist') is not None:
            temp_model = GetReviewChecklistResponseBodyDataChecklist()
            self.checklist = temp_model.from_map(m['checklist'])
        return self


class GetReviewChecklistResponseBody(TeaModel):
    def __init__(
        self,
        data: GetReviewChecklistResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = GetReviewChecklistResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class GetReviewChecklistResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetReviewChecklistResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = GetReviewChecklistResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListReviewChecklistsHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class ListReviewChecklistsRequest(TeaModel):
    def __init__(self):
        pass

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        return self


class ListReviewChecklistsResponseBodyDataChecklistsRulesItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class ListReviewChecklistsResponseBodyDataChecklistsRules(TeaModel):
    def __init__(
        self,
        custom: bool = None,
        description: str = None,
        id: str = None,
        items: List[ListReviewChecklistsResponseBodyDataChecklistsRulesItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.custom = custom
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.custom is not None:
            result['custom'] = self.custom
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = ListReviewChecklistsResponseBodyDataChecklistsRulesItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class ListReviewChecklistsResponseBodyDataChecklists(TeaModel):
    def __init__(
        self,
        created_at: str = None,
        id: str = None,
        name: str = None,
        rules: List[ListReviewChecklistsResponseBodyDataChecklistsRules] = None,
        updated_at: str = None,
        version: int = None,
    ):
        self.created_at = created_at
        self.id = id
        self.name = name
        self.rules = rules
        self.updated_at = updated_at
        self.version = version

    def validate(self):
        if self.rules:
            for k in self.rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.created_at is not None:
            result['created_at'] = self.created_at
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        result['rules'] = []
        if self.rules is not None:
            for k in self.rules:
                result['rules'].append(k.to_map() if k else None)
        if self.updated_at is not None:
            result['updated_at'] = self.updated_at
        if self.version is not None:
            result['version'] = self.version
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('created_at') is not None:
            self.created_at = m.get('created_at')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.rules = []
        if m.get('rules') is not None:
            for k in m.get('rules'):
                temp_model = ListReviewChecklistsResponseBodyDataChecklistsRules()
                self.rules.append(temp_model.from_map(k))
        if m.get('updated_at') is not None:
            self.updated_at = m.get('updated_at')
        if m.get('version') is not None:
            self.version = m.get('version')
        return self


class ListReviewChecklistsResponseBodyData(TeaModel):
    def __init__(
        self,
        checklists: List[ListReviewChecklistsResponseBodyDataChecklists] = None,
        corp_id: str = None,
    ):
        self.checklists = checklists
        self.corp_id = corp_id

    def validate(self):
        if self.checklists:
            for k in self.checklists:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['checklists'] = []
        if self.checklists is not None:
            for k in self.checklists:
                result['checklists'].append(k.to_map() if k else None)
        if self.corp_id is not None:
            result['corp_id'] = self.corp_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.checklists = []
        if m.get('checklists') is not None:
            for k in m.get('checklists'):
                temp_model = ListReviewChecklistsResponseBodyDataChecklists()
                self.checklists.append(temp_model.from_map(k))
        if m.get('corp_id') is not None:
            self.corp_id = m.get('corp_id')
        return self


class ListReviewChecklistsResponseBody(TeaModel):
    def __init__(
        self,
        data: ListReviewChecklistsResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = ListReviewChecklistsResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class ListReviewChecklistsResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListReviewChecklistsResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = ListReviewChecklistsResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class OpenEsignFreeTrailHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class OpenEsignFreeTrailRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        extension: Dict[str, str] = None,
    ):
        # This parameter is required.
        self.corp_id = corp_id
        self.extension = extension

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.extension is not None:
            result['extension'] = self.extension
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        return self


class OpenEsignFreeTrailResponseBodyResult(TeaModel):
    def __init__(
        self,
        message: str = None,
        success: bool = None,
    ):
        self.message = message
        # This parameter is required.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.message is not None:
            result['message'] = self.message
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('message') is not None:
            self.message = m.get('message')
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class OpenEsignFreeTrailResponseBody(TeaModel):
    def __init__(
        self,
        result: OpenEsignFreeTrailResponseBodyResult = None,
        success: bool = None,
    ):
        # This parameter is required.
        self.result = result
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = OpenEsignFreeTrailResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class OpenEsignFreeTrailResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: OpenEsignFreeTrailResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = OpenEsignFreeTrailResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryAdvancedContractVersionHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryAdvancedContractVersionRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        extension: Dict[str, str] = None,
    ):
        self.corp_id = corp_id
        self.extension = extension

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.extension is not None:
            result['extension'] = self.extension
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        return self


class QueryAdvancedContractVersionResponseBodyResult(TeaModel):
    def __init__(
        self,
        enable_esign_attachment_sign: bool = None,
        extension: Dict[str, str] = None,
        version: str = None,
    ):
        self.enable_esign_attachment_sign = enable_esign_attachment_sign
        self.extension = extension
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.enable_esign_attachment_sign is not None:
            result['enableEsignAttachmentSign'] = self.enable_esign_attachment_sign
        if self.extension is not None:
            result['extension'] = self.extension
        if self.version is not None:
            result['version'] = self.version
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enableEsignAttachmentSign') is not None:
            self.enable_esign_attachment_sign = m.get('enableEsignAttachmentSign')
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        if m.get('version') is not None:
            self.version = m.get('version')
        return self


class QueryAdvancedContractVersionResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryAdvancedContractVersionResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryAdvancedContractVersionResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryAdvancedContractVersionResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryAdvancedContractVersionResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryAdvancedContractVersionResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractAppsCompareResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractAppsCompareResultRequest(TeaModel):
    def __init__(
        self,
        compare_task_id: str = None,
        request_id: str = None,
        union_id: str = None,
    ):
        # This parameter is required.
        self.compare_task_id = compare_task_id
        # This parameter is required.
        self.request_id = request_id
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.compare_task_id is not None:
            result['compareTaskId'] = self.compare_task_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compareTaskId') is not None:
            self.compare_task_id = m.get('compareTaskId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class QueryContractAppsCompareResultResponseBodyResultDataCompareDetailDetails(TeaModel):
    def __init__(
        self,
        compare_words: str = None,
        original_words: str = None,
        type: int = None,
    ):
        self.compare_words = compare_words
        self.original_words = original_words
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.compare_words is not None:
            result['compareWords'] = self.compare_words
        if self.original_words is not None:
            result['originalWords'] = self.original_words
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compareWords') is not None:
            self.compare_words = m.get('compareWords')
        if m.get('originalWords') is not None:
            self.original_words = m.get('originalWords')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class QueryContractAppsCompareResultResponseBodyResultDataCompareDetailDifferenceCount(TeaModel):
    def __init__(
        self,
        add: int = None,
        delete: int = None,
        replace: int = None,
        total: int = None,
    ):
        self.add = add
        self.delete = delete
        self.replace = replace
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.add is not None:
            result['add'] = self.add
        if self.delete is not None:
            result['delete'] = self.delete
        if self.replace is not None:
            result['replace'] = self.replace
        if self.total is not None:
            result['total'] = self.total
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('add') is not None:
            self.add = m.get('add')
        if m.get('delete') is not None:
            self.delete = m.get('delete')
        if m.get('replace') is not None:
            self.replace = m.get('replace')
        if m.get('total') is not None:
            self.total = m.get('total')
        return self


class QueryContractAppsCompareResultResponseBodyResultDataCompareDetail(TeaModel):
    def __init__(
        self,
        details: List[QueryContractAppsCompareResultResponseBodyResultDataCompareDetailDetails] = None,
        difference_count: QueryContractAppsCompareResultResponseBodyResultDataCompareDetailDifferenceCount = None,
    ):
        self.details = details
        self.difference_count = difference_count

    def validate(self):
        if self.details:
            for k in self.details:
                if k:
                    k.validate()
        if self.difference_count:
            self.difference_count.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['details'] = []
        if self.details is not None:
            for k in self.details:
                result['details'].append(k.to_map() if k else None)
        if self.difference_count is not None:
            result['differenceCount'] = self.difference_count.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.details = []
        if m.get('details') is not None:
            for k in m.get('details'):
                temp_model = QueryContractAppsCompareResultResponseBodyResultDataCompareDetailDetails()
                self.details.append(temp_model.from_map(k))
        if m.get('differenceCount') is not None:
            temp_model = QueryContractAppsCompareResultResponseBodyResultDataCompareDetailDifferenceCount()
            self.difference_count = temp_model.from_map(m['differenceCount'])
        return self


class QueryContractAppsCompareResultResponseBodyResultData(TeaModel):
    def __init__(
        self,
        compare_detail: QueryContractAppsCompareResultResponseBodyResultDataCompareDetail = None,
        compare_detail_url: str = None,
        compare_status: str = None,
    ):
        self.compare_detail = compare_detail
        self.compare_detail_url = compare_detail_url
        self.compare_status = compare_status

    def validate(self):
        if self.compare_detail:
            self.compare_detail.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.compare_detail is not None:
            result['compareDetail'] = self.compare_detail.to_map()
        if self.compare_detail_url is not None:
            result['compareDetailUrl'] = self.compare_detail_url
        if self.compare_status is not None:
            result['compareStatus'] = self.compare_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compareDetail') is not None:
            temp_model = QueryContractAppsCompareResultResponseBodyResultDataCompareDetail()
            self.compare_detail = temp_model.from_map(m['compareDetail'])
        if m.get('compareDetailUrl') is not None:
            self.compare_detail_url = m.get('compareDetailUrl')
        if m.get('compareStatus') is not None:
            self.compare_status = m.get('compareStatus')
        return self


class QueryContractAppsCompareResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryContractAppsCompareResultResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryContractAppsCompareResultResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractAppsCompareResultResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryContractAppsCompareResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryContractAppsCompareResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractAppsCompareResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractAppsCompareResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractAppsCompareResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractAppsExtractResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractAppsExtractResultRequest(TeaModel):
    def __init__(
        self,
        extract_task_id: str = None,
        request_id: str = None,
        union_id: str = None,
    ):
        # This parameter is required.
        self.extract_task_id = extract_task_id
        # This parameter is required.
        self.request_id = request_id
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.extract_task_id is not None:
            result['extractTaskId'] = self.extract_task_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extractTaskId') is not None:
            self.extract_task_id = m.get('extractTaskId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class QueryContractAppsExtractResultResponseBodyResultDataExtractEntities(TeaModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.key is not None:
            result['key'] = self.key
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class QueryContractAppsExtractResultResponseBodyResultData(TeaModel):
    def __init__(
        self,
        extract_entities: List[QueryContractAppsExtractResultResponseBodyResultDataExtractEntities] = None,
        extract_status: str = None,
    ):
        self.extract_entities = extract_entities
        self.extract_status = extract_status

    def validate(self):
        if self.extract_entities:
            for k in self.extract_entities:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['extractEntities'] = []
        if self.extract_entities is not None:
            for k in self.extract_entities:
                result['extractEntities'].append(k.to_map() if k else None)
        if self.extract_status is not None:
            result['extractStatus'] = self.extract_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.extract_entities = []
        if m.get('extractEntities') is not None:
            for k in m.get('extractEntities'):
                temp_model = QueryContractAppsExtractResultResponseBodyResultDataExtractEntities()
                self.extract_entities.append(temp_model.from_map(k))
        if m.get('extractStatus') is not None:
            self.extract_status = m.get('extractStatus')
        return self


class QueryContractAppsExtractResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryContractAppsExtractResultResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryContractAppsExtractResultResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractAppsExtractResultResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryContractAppsExtractResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryContractAppsExtractResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractAppsExtractResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractAppsExtractResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractAppsExtractResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractAppsReviewResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractAppsReviewResultRequest(TeaModel):
    def __init__(
        self,
        request_id: str = None,
        review_task_id: str = None,
        union_id: str = None,
    ):
        # This parameter is required.
        self.request_id = request_id
        # This parameter is required.
        self.review_task_id = review_task_id
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.review_task_id is not None:
            result['reviewTaskId'] = self.review_task_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('reviewTaskId') is not None:
            self.review_task_id = m.get('reviewTaskId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class QueryContractAppsReviewResultResponseBodyResultDataReviewRiskDetailSubRisks(TeaModel):
    def __init__(
        self,
        original_content: str = None,
        result_content: str = None,
        result_type: str = None,
        risk_brief: str = None,
        risk_clause: str = None,
        risk_explain: str = None,
    ):
        self.original_content = original_content
        self.result_content = result_content
        self.result_type = result_type
        self.risk_brief = risk_brief
        self.risk_clause = risk_clause
        self.risk_explain = risk_explain

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.original_content is not None:
            result['originalContent'] = self.original_content
        if self.result_content is not None:
            result['resultContent'] = self.result_content
        if self.result_type is not None:
            result['resultType'] = self.result_type
        if self.risk_brief is not None:
            result['riskBrief'] = self.risk_brief
        if self.risk_clause is not None:
            result['riskClause'] = self.risk_clause
        if self.risk_explain is not None:
            result['riskExplain'] = self.risk_explain
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('originalContent') is not None:
            self.original_content = m.get('originalContent')
        if m.get('resultContent') is not None:
            self.result_content = m.get('resultContent')
        if m.get('resultType') is not None:
            self.result_type = m.get('resultType')
        if m.get('riskBrief') is not None:
            self.risk_brief = m.get('riskBrief')
        if m.get('riskClause') is not None:
            self.risk_clause = m.get('riskClause')
        if m.get('riskExplain') is not None:
            self.risk_explain = m.get('riskExplain')
        return self


class QueryContractAppsReviewResultResponseBodyResultDataReviewRiskDetail(TeaModel):
    def __init__(
        self,
        examine_brief: str = None,
        examine_result: str = None,
        examine_status: str = None,
        risk_level: str = None,
        rule_sequence: str = None,
        rule_tag: str = None,
        rule_title: str = None,
        sub_risks: List[QueryContractAppsReviewResultResponseBodyResultDataReviewRiskDetailSubRisks] = None,
    ):
        self.examine_brief = examine_brief
        self.examine_result = examine_result
        self.examine_status = examine_status
        self.risk_level = risk_level
        self.rule_sequence = rule_sequence
        self.rule_tag = rule_tag
        self.rule_title = rule_title
        self.sub_risks = sub_risks

    def validate(self):
        if self.sub_risks:
            for k in self.sub_risks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.examine_brief is not None:
            result['examineBrief'] = self.examine_brief
        if self.examine_result is not None:
            result['examineResult'] = self.examine_result
        if self.examine_status is not None:
            result['examineStatus'] = self.examine_status
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.rule_sequence is not None:
            result['ruleSequence'] = self.rule_sequence
        if self.rule_tag is not None:
            result['ruleTag'] = self.rule_tag
        if self.rule_title is not None:
            result['ruleTitle'] = self.rule_title
        result['subRisks'] = []
        if self.sub_risks is not None:
            for k in self.sub_risks:
                result['subRisks'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('examineBrief') is not None:
            self.examine_brief = m.get('examineBrief')
        if m.get('examineResult') is not None:
            self.examine_result = m.get('examineResult')
        if m.get('examineStatus') is not None:
            self.examine_status = m.get('examineStatus')
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('ruleSequence') is not None:
            self.rule_sequence = m.get('ruleSequence')
        if m.get('ruleTag') is not None:
            self.rule_tag = m.get('ruleTag')
        if m.get('ruleTitle') is not None:
            self.rule_title = m.get('ruleTitle')
        self.sub_risks = []
        if m.get('subRisks') is not None:
            for k in m.get('subRisks'):
                temp_model = QueryContractAppsReviewResultResponseBodyResultDataReviewRiskDetailSubRisks()
                self.sub_risks.append(temp_model.from_map(k))
        return self


class QueryContractAppsReviewResultResponseBodyResultDataReviewRiskOverview(TeaModel):
    def __init__(
        self,
        has_risk: bool = None,
        high_risk: int = None,
        low_risk: int = None,
        medium_risk: int = None,
    ):
        self.has_risk = has_risk
        self.high_risk = high_risk
        self.low_risk = low_risk
        self.medium_risk = medium_risk

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.has_risk is not None:
            result['hasRisk'] = self.has_risk
        if self.high_risk is not None:
            result['highRisk'] = self.high_risk
        if self.low_risk is not None:
            result['lowRisk'] = self.low_risk
        if self.medium_risk is not None:
            result['mediumRisk'] = self.medium_risk
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasRisk') is not None:
            self.has_risk = m.get('hasRisk')
        if m.get('highRisk') is not None:
            self.high_risk = m.get('highRisk')
        if m.get('lowRisk') is not None:
            self.low_risk = m.get('lowRisk')
        if m.get('mediumRisk') is not None:
            self.medium_risk = m.get('mediumRisk')
        return self


class QueryContractAppsReviewResultResponseBodyResultDataReviewStatus(TeaModel):
    def __init__(
        self,
        overview: str = None,
        result: str = None,
        rule: str = None,
        stage: str = None,
    ):
        self.overview = overview
        self.result = result
        self.rule = rule
        self.stage = stage

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.overview is not None:
            result['overview'] = self.overview
        if self.result is not None:
            result['result'] = self.result
        if self.rule is not None:
            result['rule'] = self.rule
        if self.stage is not None:
            result['stage'] = self.stage
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('overview') is not None:
            self.overview = m.get('overview')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('rule') is not None:
            self.rule = m.get('rule')
        if m.get('stage') is not None:
            self.stage = m.get('stage')
        return self


class QueryContractAppsReviewResultResponseBodyResultData(TeaModel):
    def __init__(
        self,
        review_detail_url: str = None,
        review_risk_detail: List[QueryContractAppsReviewResultResponseBodyResultDataReviewRiskDetail] = None,
        review_risk_overview: QueryContractAppsReviewResultResponseBodyResultDataReviewRiskOverview = None,
        review_status: QueryContractAppsReviewResultResponseBodyResultDataReviewStatus = None,
    ):
        self.review_detail_url = review_detail_url
        self.review_risk_detail = review_risk_detail
        self.review_risk_overview = review_risk_overview
        self.review_status = review_status

    def validate(self):
        if self.review_risk_detail:
            for k in self.review_risk_detail:
                if k:
                    k.validate()
        if self.review_risk_overview:
            self.review_risk_overview.validate()
        if self.review_status:
            self.review_status.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.review_detail_url is not None:
            result['reviewDetailUrl'] = self.review_detail_url
        result['reviewRiskDetail'] = []
        if self.review_risk_detail is not None:
            for k in self.review_risk_detail:
                result['reviewRiskDetail'].append(k.to_map() if k else None)
        if self.review_risk_overview is not None:
            result['reviewRiskOverview'] = self.review_risk_overview.to_map()
        if self.review_status is not None:
            result['reviewStatus'] = self.review_status.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('reviewDetailUrl') is not None:
            self.review_detail_url = m.get('reviewDetailUrl')
        self.review_risk_detail = []
        if m.get('reviewRiskDetail') is not None:
            for k in m.get('reviewRiskDetail'):
                temp_model = QueryContractAppsReviewResultResponseBodyResultDataReviewRiskDetail()
                self.review_risk_detail.append(temp_model.from_map(k))
        if m.get('reviewRiskOverview') is not None:
            temp_model = QueryContractAppsReviewResultResponseBodyResultDataReviewRiskOverview()
            self.review_risk_overview = temp_model.from_map(m['reviewRiskOverview'])
        if m.get('reviewStatus') is not None:
            temp_model = QueryContractAppsReviewResultResponseBodyResultDataReviewStatus()
            self.review_status = temp_model.from_map(m['reviewStatus'])
        return self


class QueryContractAppsReviewResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryContractAppsReviewResultResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryContractAppsReviewResultResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractAppsReviewResultResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryContractAppsReviewResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryContractAppsReviewResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractAppsReviewResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractAppsReviewResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractAppsReviewResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractAppsTermsExtractResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractAppsTermsExtractResultRequest(TeaModel):
    def __init__(
        self,
        extract_task_id: str = None,
        request_id: str = None,
        union_id: str = None,
    ):
        # This parameter is required.
        self.extract_task_id = extract_task_id
        # This parameter is required.
        self.request_id = request_id
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.extract_task_id is not None:
            result['extractTaskId'] = self.extract_task_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extractTaskId') is not None:
            self.extract_task_id = m.get('extractTaskId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class QueryContractAppsTermsExtractResultResponseBodyResultDataExtractedContentsTermContents(TeaModel):
    def __init__(
        self,
        detail_term: str = None,
        exist: str = None,
        short_term: str = None,
        term_category: str = None,
    ):
        self.detail_term = detail_term
        self.exist = exist
        self.short_term = short_term
        self.term_category = term_category

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.detail_term is not None:
            result['detailTerm'] = self.detail_term
        if self.exist is not None:
            result['exist'] = self.exist
        if self.short_term is not None:
            result['shortTerm'] = self.short_term
        if self.term_category is not None:
            result['termCategory'] = self.term_category
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('detailTerm') is not None:
            self.detail_term = m.get('detailTerm')
        if m.get('exist') is not None:
            self.exist = m.get('exist')
        if m.get('shortTerm') is not None:
            self.short_term = m.get('shortTerm')
        if m.get('termCategory') is not None:
            self.term_category = m.get('termCategory')
        return self


class QueryContractAppsTermsExtractResultResponseBodyResultDataExtractedContents(TeaModel):
    def __init__(
        self,
        rule_category: str = None,
        term_contents: List[QueryContractAppsTermsExtractResultResponseBodyResultDataExtractedContentsTermContents] = None,
    ):
        self.rule_category = rule_category
        self.term_contents = term_contents

    def validate(self):
        if self.term_contents:
            for k in self.term_contents:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.rule_category is not None:
            result['ruleCategory'] = self.rule_category
        result['termContents'] = []
        if self.term_contents is not None:
            for k in self.term_contents:
                result['termContents'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ruleCategory') is not None:
            self.rule_category = m.get('ruleCategory')
        self.term_contents = []
        if m.get('termContents') is not None:
            for k in m.get('termContents'):
                temp_model = QueryContractAppsTermsExtractResultResponseBodyResultDataExtractedContentsTermContents()
                self.term_contents.append(temp_model.from_map(k))
        return self


class QueryContractAppsTermsExtractResultResponseBodyResultData(TeaModel):
    def __init__(
        self,
        extracted_contents: List[QueryContractAppsTermsExtractResultResponseBodyResultDataExtractedContents] = None,
        status: str = None,
    ):
        self.extracted_contents = extracted_contents
        self.status = status

    def validate(self):
        if self.extracted_contents:
            for k in self.extracted_contents:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['extractedContents'] = []
        if self.extracted_contents is not None:
            for k in self.extracted_contents:
                result['extractedContents'].append(k.to_map() if k else None)
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.extracted_contents = []
        if m.get('extractedContents') is not None:
            for k in m.get('extractedContents'):
                temp_model = QueryContractAppsTermsExtractResultResponseBodyResultDataExtractedContents()
                self.extracted_contents.append(temp_model.from_map(k))
        if m.get('status') is not None:
            self.status = m.get('status')
        return self


class QueryContractAppsTermsExtractResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryContractAppsTermsExtractResultResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryContractAppsTermsExtractResultResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractAppsTermsExtractResultResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryContractAppsTermsExtractResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryContractAppsTermsExtractResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractAppsTermsExtractResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractAppsTermsExtractResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractAppsTermsExtractResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractCompareListHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractCompareListRequest(TeaModel):
    def __init__(
        self,
        end_time: str = None,
        page_num: int = None,
        page_size: int = None,
        request_id: str = None,
        start_time: str = None,
        status: str = None,
        union_id: str = None,
    ):
        self.end_time = end_time
        self.page_num = page_num
        self.page_size = page_size
        self.request_id = request_id
        self.start_time = start_time
        self.status = status
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.page_num is not None:
            result['pageNum'] = self.page_num
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.status is not None:
            result['status'] = self.status
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('pageNum') is not None:
            self.page_num = m.get('pageNum')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class QueryContractCompareListResponseBodyResultData(TeaModel):
    def __init__(
        self,
        comparative_file_name: str = None,
        compare_status: str = None,
        compare_task_id: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        initiator_uid: str = None,
        request_id: str = None,
        result: str = None,
        standard_file_name: str = None,
    ):
        self.comparative_file_name = comparative_file_name
        self.compare_status = compare_status
        self.compare_task_id = compare_task_id
        self.gmt_create = gmt_create
        self.gmt_modified = gmt_modified
        self.initiator_uid = initiator_uid
        self.request_id = request_id
        self.result = result
        self.standard_file_name = standard_file_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.comparative_file_name is not None:
            result['comparativeFileName'] = self.comparative_file_name
        if self.compare_status is not None:
            result['compareStatus'] = self.compare_status
        if self.compare_task_id is not None:
            result['compareTaskId'] = self.compare_task_id
        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create
        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified
        if self.initiator_uid is not None:
            result['initiatorUid'] = self.initiator_uid
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.result is not None:
            result['result'] = self.result
        if self.standard_file_name is not None:
            result['standardFileName'] = self.standard_file_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('comparativeFileName') is not None:
            self.comparative_file_name = m.get('comparativeFileName')
        if m.get('compareStatus') is not None:
            self.compare_status = m.get('compareStatus')
        if m.get('compareTaskId') is not None:
            self.compare_task_id = m.get('compareTaskId')
        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')
        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')
        if m.get('initiatorUid') is not None:
            self.initiator_uid = m.get('initiatorUid')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('standardFileName') is not None:
            self.standard_file_name = m.get('standardFileName')
        return self


class QueryContractCompareListResponseBodyResult(TeaModel):
    def __init__(
        self,
        current_page: int = None,
        data: List[QueryContractCompareListResponseBodyResultData] = None,
        total_count: int = None,
    ):
        self.current_page = current_page
        self.data = data
        self.total_count = total_count

    def validate(self):
        if self.data:
            for k in self.data:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.current_page is not None:
            result['currentPage'] = self.current_page
        result['data'] = []
        if self.data is not None:
            for k in self.data:
                result['data'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('currentPage') is not None:
            self.current_page = m.get('currentPage')
        self.data = []
        if m.get('data') is not None:
            for k in m.get('data'):
                temp_model = QueryContractCompareListResponseBodyResultData()
                self.data.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class QueryContractCompareListResponseBody(TeaModel):
    def __init__(
        self,
        error_code: str = None,
        error_msg: str = None,
        result: QueryContractCompareListResponseBodyResult = None,
        success: bool = None,
    ):
        self.error_code = error_code
        self.error_msg = error_msg
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.error_code is not None:
            result['errorCode'] = self.error_code
        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')
        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')
        if m.get('result') is not None:
            temp_model = QueryContractCompareListResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractCompareListResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractCompareListResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractCompareListResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractCompareResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractCompareResultRequest(TeaModel):
    def __init__(
        self,
        compare_task_id: str = None,
        request_id: str = None,
    ):
        # This parameter is required.
        self.compare_task_id = compare_task_id
        # This parameter is required.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.compare_task_id is not None:
            result['compareTaskId'] = self.compare_task_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compareTaskId') is not None:
            self.compare_task_id = m.get('compareTaskId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractCompareResultResponseBodyResultDataCompareDetailDetails(TeaModel):
    def __init__(
        self,
        compare_words: str = None,
        original_words: str = None,
        type: int = None,
    ):
        self.compare_words = compare_words
        self.original_words = original_words
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.compare_words is not None:
            result['compareWords'] = self.compare_words
        if self.original_words is not None:
            result['originalWords'] = self.original_words
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compareWords') is not None:
            self.compare_words = m.get('compareWords')
        if m.get('originalWords') is not None:
            self.original_words = m.get('originalWords')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class QueryContractCompareResultResponseBodyResultDataCompareDetailDifferenceCount(TeaModel):
    def __init__(
        self,
        add: int = None,
        delete: int = None,
        replace: int = None,
        total: int = None,
    ):
        self.add = add
        self.delete = delete
        self.replace = replace
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.add is not None:
            result['add'] = self.add
        if self.delete is not None:
            result['delete'] = self.delete
        if self.replace is not None:
            result['replace'] = self.replace
        if self.total is not None:
            result['total'] = self.total
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('add') is not None:
            self.add = m.get('add')
        if m.get('delete') is not None:
            self.delete = m.get('delete')
        if m.get('replace') is not None:
            self.replace = m.get('replace')
        if m.get('total') is not None:
            self.total = m.get('total')
        return self


class QueryContractCompareResultResponseBodyResultDataCompareDetail(TeaModel):
    def __init__(
        self,
        details: List[QueryContractCompareResultResponseBodyResultDataCompareDetailDetails] = None,
        difference_count: QueryContractCompareResultResponseBodyResultDataCompareDetailDifferenceCount = None,
    ):
        self.details = details
        self.difference_count = difference_count

    def validate(self):
        if self.details:
            for k in self.details:
                if k:
                    k.validate()
        if self.difference_count:
            self.difference_count.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['details'] = []
        if self.details is not None:
            for k in self.details:
                result['details'].append(k.to_map() if k else None)
        if self.difference_count is not None:
            result['differenceCount'] = self.difference_count.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.details = []
        if m.get('details') is not None:
            for k in m.get('details'):
                temp_model = QueryContractCompareResultResponseBodyResultDataCompareDetailDetails()
                self.details.append(temp_model.from_map(k))
        if m.get('differenceCount') is not None:
            temp_model = QueryContractCompareResultResponseBodyResultDataCompareDetailDifferenceCount()
            self.difference_count = temp_model.from_map(m['differenceCount'])
        return self


class QueryContractCompareResultResponseBodyResultData(TeaModel):
    def __init__(
        self,
        compare_detail: QueryContractCompareResultResponseBodyResultDataCompareDetail = None,
        compare_detail_url: str = None,
        compare_status: str = None,
    ):
        self.compare_detail = compare_detail
        self.compare_detail_url = compare_detail_url
        self.compare_status = compare_status

    def validate(self):
        if self.compare_detail:
            self.compare_detail.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.compare_detail is not None:
            result['compareDetail'] = self.compare_detail.to_map()
        if self.compare_detail_url is not None:
            result['compareDetailUrl'] = self.compare_detail_url
        if self.compare_status is not None:
            result['compareStatus'] = self.compare_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('compareDetail') is not None:
            temp_model = QueryContractCompareResultResponseBodyResultDataCompareDetail()
            self.compare_detail = temp_model.from_map(m['compareDetail'])
        if m.get('compareDetailUrl') is not None:
            self.compare_detail_url = m.get('compareDetailUrl')
        if m.get('compareStatus') is not None:
            self.compare_status = m.get('compareStatus')
        return self


class QueryContractCompareResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryContractCompareResultResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryContractCompareResultResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractCompareResultResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryContractCompareResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryContractCompareResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractCompareResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractCompareResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractCompareResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractExtractResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractExtractResultRequest(TeaModel):
    def __init__(
        self,
        extract_task_id: str = None,
        request_id: str = None,
    ):
        # This parameter is required.
        self.extract_task_id = extract_task_id
        # This parameter is required.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.extract_task_id is not None:
            result['extractTaskId'] = self.extract_task_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extractTaskId') is not None:
            self.extract_task_id = m.get('extractTaskId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractExtractResultResponseBodyResultDataExtractEntities(TeaModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.key is not None:
            result['key'] = self.key
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('key') is not None:
            self.key = m.get('key')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class QueryContractExtractResultResponseBodyResultData(TeaModel):
    def __init__(
        self,
        extract_entities: List[QueryContractExtractResultResponseBodyResultDataExtractEntities] = None,
        extract_status: str = None,
    ):
        self.extract_entities = extract_entities
        self.extract_status = extract_status

    def validate(self):
        if self.extract_entities:
            for k in self.extract_entities:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['extractEntities'] = []
        if self.extract_entities is not None:
            for k in self.extract_entities:
                result['extractEntities'].append(k.to_map() if k else None)
        if self.extract_status is not None:
            result['extractStatus'] = self.extract_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.extract_entities = []
        if m.get('extractEntities') is not None:
            for k in m.get('extractEntities'):
                temp_model = QueryContractExtractResultResponseBodyResultDataExtractEntities()
                self.extract_entities.append(temp_model.from_map(k))
        if m.get('extractStatus') is not None:
            self.extract_status = m.get('extractStatus')
        return self


class QueryContractExtractResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryContractExtractResultResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryContractExtractResultResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractExtractResultResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryContractExtractResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryContractExtractResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractExtractResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractExtractResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractExtractResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractReviewResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractReviewResultRequest(TeaModel):
    def __init__(
        self,
        request_id: str = None,
        review_task_id: str = None,
    ):
        # This parameter is required.
        self.request_id = request_id
        # This parameter is required.
        self.review_task_id = review_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.review_task_id is not None:
            result['reviewTaskId'] = self.review_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('reviewTaskId') is not None:
            self.review_task_id = m.get('reviewTaskId')
        return self


class QueryContractReviewResultResponseBodyResultDataReviewRiskDetailSubRisks(TeaModel):
    def __init__(
        self,
        original_content: str = None,
        result_content: str = None,
        result_type: str = None,
        risk_brief: str = None,
        risk_clause: str = None,
        risk_explain: str = None,
    ):
        self.original_content = original_content
        self.result_content = result_content
        self.result_type = result_type
        self.risk_brief = risk_brief
        self.risk_clause = risk_clause
        self.risk_explain = risk_explain

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.original_content is not None:
            result['originalContent'] = self.original_content
        if self.result_content is not None:
            result['resultContent'] = self.result_content
        if self.result_type is not None:
            result['resultType'] = self.result_type
        if self.risk_brief is not None:
            result['riskBrief'] = self.risk_brief
        if self.risk_clause is not None:
            result['riskClause'] = self.risk_clause
        if self.risk_explain is not None:
            result['riskExplain'] = self.risk_explain
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('originalContent') is not None:
            self.original_content = m.get('originalContent')
        if m.get('resultContent') is not None:
            self.result_content = m.get('resultContent')
        if m.get('resultType') is not None:
            self.result_type = m.get('resultType')
        if m.get('riskBrief') is not None:
            self.risk_brief = m.get('riskBrief')
        if m.get('riskClause') is not None:
            self.risk_clause = m.get('riskClause')
        if m.get('riskExplain') is not None:
            self.risk_explain = m.get('riskExplain')
        return self


class QueryContractReviewResultResponseBodyResultDataReviewRiskDetail(TeaModel):
    def __init__(
        self,
        examine_brief: str = None,
        examine_result: str = None,
        examine_status: str = None,
        risk_level: str = None,
        rule_sequence: str = None,
        rule_tag: str = None,
        rule_title: str = None,
        sub_risks: List[QueryContractReviewResultResponseBodyResultDataReviewRiskDetailSubRisks] = None,
    ):
        self.examine_brief = examine_brief
        self.examine_result = examine_result
        self.examine_status = examine_status
        self.risk_level = risk_level
        self.rule_sequence = rule_sequence
        self.rule_tag = rule_tag
        self.rule_title = rule_title
        self.sub_risks = sub_risks

    def validate(self):
        if self.sub_risks:
            for k in self.sub_risks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.examine_brief is not None:
            result['examineBrief'] = self.examine_brief
        if self.examine_result is not None:
            result['examineResult'] = self.examine_result
        if self.examine_status is not None:
            result['examineStatus'] = self.examine_status
        if self.risk_level is not None:
            result['riskLevel'] = self.risk_level
        if self.rule_sequence is not None:
            result['ruleSequence'] = self.rule_sequence
        if self.rule_tag is not None:
            result['ruleTag'] = self.rule_tag
        if self.rule_title is not None:
            result['ruleTitle'] = self.rule_title
        result['subRisks'] = []
        if self.sub_risks is not None:
            for k in self.sub_risks:
                result['subRisks'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('examineBrief') is not None:
            self.examine_brief = m.get('examineBrief')
        if m.get('examineResult') is not None:
            self.examine_result = m.get('examineResult')
        if m.get('examineStatus') is not None:
            self.examine_status = m.get('examineStatus')
        if m.get('riskLevel') is not None:
            self.risk_level = m.get('riskLevel')
        if m.get('ruleSequence') is not None:
            self.rule_sequence = m.get('ruleSequence')
        if m.get('ruleTag') is not None:
            self.rule_tag = m.get('ruleTag')
        if m.get('ruleTitle') is not None:
            self.rule_title = m.get('ruleTitle')
        self.sub_risks = []
        if m.get('subRisks') is not None:
            for k in m.get('subRisks'):
                temp_model = QueryContractReviewResultResponseBodyResultDataReviewRiskDetailSubRisks()
                self.sub_risks.append(temp_model.from_map(k))
        return self


class QueryContractReviewResultResponseBodyResultDataReviewRiskOverview(TeaModel):
    def __init__(
        self,
        has_risk: bool = None,
        high_risk: int = None,
        low_risk: int = None,
        medium_risk: int = None,
    ):
        self.has_risk = has_risk
        self.high_risk = high_risk
        self.low_risk = low_risk
        self.medium_risk = medium_risk

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.has_risk is not None:
            result['hasRisk'] = self.has_risk
        if self.high_risk is not None:
            result['highRisk'] = self.high_risk
        if self.low_risk is not None:
            result['lowRisk'] = self.low_risk
        if self.medium_risk is not None:
            result['mediumRisk'] = self.medium_risk
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasRisk') is not None:
            self.has_risk = m.get('hasRisk')
        if m.get('highRisk') is not None:
            self.high_risk = m.get('highRisk')
        if m.get('lowRisk') is not None:
            self.low_risk = m.get('lowRisk')
        if m.get('mediumRisk') is not None:
            self.medium_risk = m.get('mediumRisk')
        return self


class QueryContractReviewResultResponseBodyResultDataReviewStatus(TeaModel):
    def __init__(
        self,
        overview: str = None,
        result: str = None,
        rule: str = None,
        stage: str = None,
    ):
        self.overview = overview
        self.result = result
        self.rule = rule
        self.stage = stage

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.overview is not None:
            result['overview'] = self.overview
        if self.result is not None:
            result['result'] = self.result
        if self.rule is not None:
            result['rule'] = self.rule
        if self.stage is not None:
            result['stage'] = self.stage
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('overview') is not None:
            self.overview = m.get('overview')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('rule') is not None:
            self.rule = m.get('rule')
        if m.get('stage') is not None:
            self.stage = m.get('stage')
        return self


class QueryContractReviewResultResponseBodyResultData(TeaModel):
    def __init__(
        self,
        review_risk_detail: List[QueryContractReviewResultResponseBodyResultDataReviewRiskDetail] = None,
        review_risk_overview: QueryContractReviewResultResponseBodyResultDataReviewRiskOverview = None,
        review_status: QueryContractReviewResultResponseBodyResultDataReviewStatus = None,
    ):
        self.review_risk_detail = review_risk_detail
        self.review_risk_overview = review_risk_overview
        self.review_status = review_status

    def validate(self):
        if self.review_risk_detail:
            for k in self.review_risk_detail:
                if k:
                    k.validate()
        if self.review_risk_overview:
            self.review_risk_overview.validate()
        if self.review_status:
            self.review_status.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['reviewRiskDetail'] = []
        if self.review_risk_detail is not None:
            for k in self.review_risk_detail:
                result['reviewRiskDetail'].append(k.to_map() if k else None)
        if self.review_risk_overview is not None:
            result['reviewRiskOverview'] = self.review_risk_overview.to_map()
        if self.review_status is not None:
            result['reviewStatus'] = self.review_status.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.review_risk_detail = []
        if m.get('reviewRiskDetail') is not None:
            for k in m.get('reviewRiskDetail'):
                temp_model = QueryContractReviewResultResponseBodyResultDataReviewRiskDetail()
                self.review_risk_detail.append(temp_model.from_map(k))
        if m.get('reviewRiskOverview') is not None:
            temp_model = QueryContractReviewResultResponseBodyResultDataReviewRiskOverview()
            self.review_risk_overview = temp_model.from_map(m['reviewRiskOverview'])
        if m.get('reviewStatus') is not None:
            temp_model = QueryContractReviewResultResponseBodyResultDataReviewStatus()
            self.review_status = temp_model.from_map(m['reviewStatus'])
        return self


class QueryContractReviewResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryContractReviewResultResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryContractReviewResultResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryContractReviewResultResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryContractReviewResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryContractReviewResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractReviewResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractReviewResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractReviewResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryContractSignInfoHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryContractSignInfoRequest(TeaModel):
    def __init__(
        self,
        contract_biz_id: str = None,
        corp_id: str = None,
        staff_id: str = None,
    ):
        self.contract_biz_id = contract_biz_id
        self.corp_id = corp_id
        self.staff_id = staff_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_biz_id is not None:
            result['contractBizId'] = self.contract_biz_id
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.staff_id is not None:
            result['staffId'] = self.staff_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractBizId') is not None:
            self.contract_biz_id = m.get('contractBizId')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')
        return self


class QueryContractSignInfoResponseBodyResultActualOriginator(TeaModel):
    def __init__(
        self,
        name: str = None,
        staff_id: str = None,
    ):
        self.name = name
        self.staff_id = staff_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.staff_id is not None:
            result['staffId'] = self.staff_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')
        return self


class QueryContractSignInfoResponseBodyResultContractAttachmentFiles(TeaModel):
    def __init__(
        self,
        file_download_url: str = None,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: int = None,
    ):
        self.file_download_url = file_download_url
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_download_url is not None:
            result['fileDownloadUrl'] = self.file_download_url
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileDownloadUrl') is not None:
            self.file_download_url = m.get('fileDownloadUrl')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class QueryContractSignInfoResponseBodyResultContractContentFiles(TeaModel):
    def __init__(
        self,
        file_download_url: str = None,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: int = None,
    ):
        self.file_download_url = file_download_url
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_download_url is not None:
            result['fileDownloadUrl'] = self.file_download_url
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileDownloadUrl') is not None:
            self.file_download_url = m.get('fileDownloadUrl')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class QueryContractSignInfoResponseBodyResultOppositeParties(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
        owner: str = None,
        phone_number: str = None,
        type: str = None,
        unique_code: str = None,
    ):
        self.code = code
        self.name = name
        self.owner = owner
        self.phone_number = phone_number
        self.type = type
        self.unique_code = unique_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.name is not None:
            result['name'] = self.name
        if self.owner is not None:
            result['owner'] = self.owner
        if self.phone_number is not None:
            result['phoneNumber'] = self.phone_number
        if self.type is not None:
            result['type'] = self.type
        if self.unique_code is not None:
            result['uniqueCode'] = self.unique_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('owner') is not None:
            self.owner = m.get('owner')
        if m.get('phoneNumber') is not None:
            self.phone_number = m.get('phoneNumber')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('uniqueCode') is not None:
            self.unique_code = m.get('uniqueCode')
        return self


class QueryContractSignInfoResponseBodyResultOurParties(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
        owner: str = None,
        phone_number: str = None,
        type: str = None,
        unique_code: str = None,
    ):
        self.code = code
        self.name = name
        self.owner = owner
        self.phone_number = phone_number
        self.type = type
        self.unique_code = unique_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.name is not None:
            result['name'] = self.name
        if self.owner is not None:
            result['owner'] = self.owner
        if self.phone_number is not None:
            result['phoneNumber'] = self.phone_number
        if self.type is not None:
            result['type'] = self.type
        if self.unique_code is not None:
            result['uniqueCode'] = self.unique_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('owner') is not None:
            self.owner = m.get('owner')
        if m.get('phoneNumber') is not None:
            self.phone_number = m.get('phoneNumber')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('uniqueCode') is not None:
            self.unique_code = m.get('uniqueCode')
        return self


class QueryContractSignInfoResponseBodyResultSigners(TeaModel):
    def __init__(
        self,
        name: str = None,
        staff_id: str = None,
    ):
        self.name = name
        self.staff_id = staff_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.staff_id is not None:
            result['staffId'] = self.staff_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')
        return self


class QueryContractSignInfoResponseBodyResult(TeaModel):
    def __init__(
        self,
        actual_originator: QueryContractSignInfoResponseBodyResultActualOriginator = None,
        amount_type: str = None,
        applicant_date: int = None,
        approve_time: int = None,
        biz_id: str = None,
        contract_amount: str = None,
        contract_amount_method: str = None,
        contract_attachment_files: List[QueryContractSignInfoResponseBodyResultContractAttachmentFiles] = None,
        contract_content_files: List[QueryContractSignInfoResponseBodyResultContractContentFiles] = None,
        contract_end_date: int = None,
        contract_id: int = None,
        contract_name: str = None,
        contract_no: str = None,
        contract_remark: str = None,
        contract_start_date: int = None,
        contract_status: str = None,
        contract_term_type: str = None,
        currency_code: str = None,
        dept_name: str = None,
        directory_name: str = None,
        effective_status: str = None,
        gmt_create: int = None,
        gmt_modified: int = None,
        opposite_parties: List[QueryContractSignInfoResponseBodyResultOppositeParties] = None,
        our_parties: List[QueryContractSignInfoResponseBodyResultOurParties] = None,
        owner_name: str = None,
        owner_staff_id: str = None,
        process_instance_id: str = None,
        signers: List[QueryContractSignInfoResponseBodyResultSigners] = None,
    ):
        self.actual_originator = actual_originator
        self.amount_type = amount_type
        self.applicant_date = applicant_date
        self.approve_time = approve_time
        self.biz_id = biz_id
        self.contract_amount = contract_amount
        self.contract_amount_method = contract_amount_method
        self.contract_attachment_files = contract_attachment_files
        self.contract_content_files = contract_content_files
        self.contract_end_date = contract_end_date
        self.contract_id = contract_id
        self.contract_name = contract_name
        self.contract_no = contract_no
        self.contract_remark = contract_remark
        self.contract_start_date = contract_start_date
        self.contract_status = contract_status
        self.contract_term_type = contract_term_type
        self.currency_code = currency_code
        self.dept_name = dept_name
        self.directory_name = directory_name
        self.effective_status = effective_status
        self.gmt_create = gmt_create
        self.gmt_modified = gmt_modified
        self.opposite_parties = opposite_parties
        self.our_parties = our_parties
        self.owner_name = owner_name
        self.owner_staff_id = owner_staff_id
        self.process_instance_id = process_instance_id
        self.signers = signers

    def validate(self):
        if self.actual_originator:
            self.actual_originator.validate()
        if self.contract_attachment_files:
            for k in self.contract_attachment_files:
                if k:
                    k.validate()
        if self.contract_content_files:
            for k in self.contract_content_files:
                if k:
                    k.validate()
        if self.opposite_parties:
            for k in self.opposite_parties:
                if k:
                    k.validate()
        if self.our_parties:
            for k in self.our_parties:
                if k:
                    k.validate()
        if self.signers:
            for k in self.signers:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.actual_originator is not None:
            result['actualOriginator'] = self.actual_originator.to_map()
        if self.amount_type is not None:
            result['amountType'] = self.amount_type
        if self.applicant_date is not None:
            result['applicantDate'] = self.applicant_date
        if self.approve_time is not None:
            result['approveTime'] = self.approve_time
        if self.biz_id is not None:
            result['bizId'] = self.biz_id
        if self.contract_amount is not None:
            result['contractAmount'] = self.contract_amount
        if self.contract_amount_method is not None:
            result['contractAmountMethod'] = self.contract_amount_method
        result['contractAttachmentFiles'] = []
        if self.contract_attachment_files is not None:
            for k in self.contract_attachment_files:
                result['contractAttachmentFiles'].append(k.to_map() if k else None)
        result['contractContentFiles'] = []
        if self.contract_content_files is not None:
            for k in self.contract_content_files:
                result['contractContentFiles'].append(k.to_map() if k else None)
        if self.contract_end_date is not None:
            result['contractEndDate'] = self.contract_end_date
        if self.contract_id is not None:
            result['contractId'] = self.contract_id
        if self.contract_name is not None:
            result['contractName'] = self.contract_name
        if self.contract_no is not None:
            result['contractNo'] = self.contract_no
        if self.contract_remark is not None:
            result['contractRemark'] = self.contract_remark
        if self.contract_start_date is not None:
            result['contractStartDate'] = self.contract_start_date
        if self.contract_status is not None:
            result['contractStatus'] = self.contract_status
        if self.contract_term_type is not None:
            result['contractTermType'] = self.contract_term_type
        if self.currency_code is not None:
            result['currencyCode'] = self.currency_code
        if self.dept_name is not None:
            result['deptName'] = self.dept_name
        if self.directory_name is not None:
            result['directoryName'] = self.directory_name
        if self.effective_status is not None:
            result['effectiveStatus'] = self.effective_status
        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create
        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified
        result['oppositeParties'] = []
        if self.opposite_parties is not None:
            for k in self.opposite_parties:
                result['oppositeParties'].append(k.to_map() if k else None)
        result['ourParties'] = []
        if self.our_parties is not None:
            for k in self.our_parties:
                result['ourParties'].append(k.to_map() if k else None)
        if self.owner_name is not None:
            result['ownerName'] = self.owner_name
        if self.owner_staff_id is not None:
            result['ownerStaffId'] = self.owner_staff_id
        if self.process_instance_id is not None:
            result['processInstanceId'] = self.process_instance_id
        result['signers'] = []
        if self.signers is not None:
            for k in self.signers:
                result['signers'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actualOriginator') is not None:
            temp_model = QueryContractSignInfoResponseBodyResultActualOriginator()
            self.actual_originator = temp_model.from_map(m['actualOriginator'])
        if m.get('amountType') is not None:
            self.amount_type = m.get('amountType')
        if m.get('applicantDate') is not None:
            self.applicant_date = m.get('applicantDate')
        if m.get('approveTime') is not None:
            self.approve_time = m.get('approveTime')
        if m.get('bizId') is not None:
            self.biz_id = m.get('bizId')
        if m.get('contractAmount') is not None:
            self.contract_amount = m.get('contractAmount')
        if m.get('contractAmountMethod') is not None:
            self.contract_amount_method = m.get('contractAmountMethod')
        self.contract_attachment_files = []
        if m.get('contractAttachmentFiles') is not None:
            for k in m.get('contractAttachmentFiles'):
                temp_model = QueryContractSignInfoResponseBodyResultContractAttachmentFiles()
                self.contract_attachment_files.append(temp_model.from_map(k))
        self.contract_content_files = []
        if m.get('contractContentFiles') is not None:
            for k in m.get('contractContentFiles'):
                temp_model = QueryContractSignInfoResponseBodyResultContractContentFiles()
                self.contract_content_files.append(temp_model.from_map(k))
        if m.get('contractEndDate') is not None:
            self.contract_end_date = m.get('contractEndDate')
        if m.get('contractId') is not None:
            self.contract_id = m.get('contractId')
        if m.get('contractName') is not None:
            self.contract_name = m.get('contractName')
        if m.get('contractNo') is not None:
            self.contract_no = m.get('contractNo')
        if m.get('contractRemark') is not None:
            self.contract_remark = m.get('contractRemark')
        if m.get('contractStartDate') is not None:
            self.contract_start_date = m.get('contractStartDate')
        if m.get('contractStatus') is not None:
            self.contract_status = m.get('contractStatus')
        if m.get('contractTermType') is not None:
            self.contract_term_type = m.get('contractTermType')
        if m.get('currencyCode') is not None:
            self.currency_code = m.get('currencyCode')
        if m.get('deptName') is not None:
            self.dept_name = m.get('deptName')
        if m.get('directoryName') is not None:
            self.directory_name = m.get('directoryName')
        if m.get('effectiveStatus') is not None:
            self.effective_status = m.get('effectiveStatus')
        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')
        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')
        self.opposite_parties = []
        if m.get('oppositeParties') is not None:
            for k in m.get('oppositeParties'):
                temp_model = QueryContractSignInfoResponseBodyResultOppositeParties()
                self.opposite_parties.append(temp_model.from_map(k))
        self.our_parties = []
        if m.get('ourParties') is not None:
            for k in m.get('ourParties'):
                temp_model = QueryContractSignInfoResponseBodyResultOurParties()
                self.our_parties.append(temp_model.from_map(k))
        if m.get('ownerName') is not None:
            self.owner_name = m.get('ownerName')
        if m.get('ownerStaffId') is not None:
            self.owner_staff_id = m.get('ownerStaffId')
        if m.get('processInstanceId') is not None:
            self.process_instance_id = m.get('processInstanceId')
        self.signers = []
        if m.get('signers') is not None:
            for k in m.get('signers'):
                temp_model = QueryContractSignInfoResponseBodyResultSigners()
                self.signers.append(temp_model.from_map(k))
        return self


class QueryContractSignInfoResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryContractSignInfoResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryContractSignInfoResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryContractSignInfoResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryContractSignInfoResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryContractSignInfoResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryFileProcessResultHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryFileProcessResultRequest(TeaModel):
    def __init__(
        self,
        render_task_id: str = None,
    ):
        self.render_task_id = render_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.render_task_id is not None:
            result['renderTaskId'] = self.render_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('renderTaskId') is not None:
            self.render_task_id = m.get('renderTaskId')
        return self


class QueryFileProcessResultResponseBodyResult(TeaModel):
    def __init__(
        self,
        download_url: str = None,
        pdf_status: str = None,
        render_task_id: str = None,
    ):
        self.download_url = download_url
        self.pdf_status = pdf_status
        self.render_task_id = render_task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.download_url is not None:
            result['downloadUrl'] = self.download_url
        if self.pdf_status is not None:
            result['pdfStatus'] = self.pdf_status
        if self.render_task_id is not None:
            result['renderTaskId'] = self.render_task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('downloadUrl') is not None:
            self.download_url = m.get('downloadUrl')
        if m.get('pdfStatus') is not None:
            self.pdf_status = m.get('pdfStatus')
        if m.get('renderTaskId') is not None:
            self.render_task_id = m.get('renderTaskId')
        return self


class QueryFileProcessResultResponseBody(TeaModel):
    def __init__(
        self,
        error_code: str = None,
        error_msg: str = None,
        result: QueryFileProcessResultResponseBodyResult = None,
        success: bool = None,
    ):
        self.error_code = error_code
        self.error_msg = error_msg
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.error_code is not None:
            result['errorCode'] = self.error_code
        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')
        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')
        if m.get('result') is not None:
            temp_model = QueryFileProcessResultResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryFileProcessResultResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryFileProcessResultResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryFileProcessResultResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QuerySignFlowDetailHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QuerySignFlowDetailRequest(TeaModel):
    def __init__(
        self,
        biz_flow_id: str = None,
        request_id: str = None,
        sign_flow_id: str = None,
    ):
        self.biz_flow_id = biz_flow_id
        self.request_id = request_id
        self.sign_flow_id = sign_flow_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.sign_flow_id is not None:
            result['signFlowId'] = self.sign_flow_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('signFlowId') is not None:
            self.sign_flow_id = m.get('signFlowId')
        return self


class QuerySignFlowDetailResponseBodyResultDataFillTasksFillerInfo(TeaModel):
    def __init__(
        self,
        psn_mobile: str = None,
        psn_name: str = None,
        user_id: str = None,
    ):
        # 脱敏手机号，可为空。
        self.psn_mobile = psn_mobile
        # 填写人姓名，可为空。
        self.psn_name = psn_name
        # OA 员工 userId，可为空。
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.psn_mobile is not None:
            result['psnMobile'] = self.psn_mobile
        if self.psn_name is not None:
            result['psnName'] = self.psn_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('psnMobile') is not None:
            self.psn_mobile = m.get('psnMobile')
        if m.get('psnName') is not None:
            self.psn_name = m.get('psnName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QuerySignFlowDetailResponseBodyResultDataFillTasks(TeaModel):
    def __init__(
        self,
        activate_time: int = None,
        biz_fill_task_id: str = None,
        create_time: int = None,
        fill_order: int = None,
        fill_task_id: str = None,
        filler_id: str = None,
        filler_info: QuerySignFlowDetailResponseBodyResultDataFillTasksFillerInfo = None,
        filler_name: str = None,
        finish_time: int = None,
        prefilled_component_count: int = None,
        task_status: str = None,
        total_component_count: int = None,
    ):
        # 激活时间，毫秒；跳过或未激活时为空。
        self.activate_time = activate_time
        # 调用方填写任务业务 ID。
        self.biz_fill_task_id = biz_fill_task_id
        # 创建时间，毫秒。
        self.create_time = create_time
        # 填写顺序。
        self.fill_order = fill_order
        # 填写任务 ID。
        self.fill_task_id = fill_task_id
        # 模板填写方 ID。
        self.filler_id = filler_id
        # 填写人信息，手机号脱敏。
        self.filler_info = filler_info
        # 填写方名称快照。
        self.filler_name = filler_name
        # 完成或跳过时间，毫秒。
        self.finish_time = finish_time
        # 发起时预填控件数。
        self.prefilled_component_count = prefilled_component_count
        # WAITING / RUNNING / FINISHED / SKIPPED / CANCELED。
        self.task_status = task_status
        # 负责控件总数。
        self.total_component_count = total_component_count

    def validate(self):
        if self.filler_info:
            self.filler_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.activate_time is not None:
            result['activateTime'] = self.activate_time
        if self.biz_fill_task_id is not None:
            result['bizFillTaskId'] = self.biz_fill_task_id
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.fill_order is not None:
            result['fillOrder'] = self.fill_order
        if self.fill_task_id is not None:
            result['fillTaskId'] = self.fill_task_id
        if self.filler_id is not None:
            result['fillerId'] = self.filler_id
        if self.filler_info is not None:
            result['fillerInfo'] = self.filler_info.to_map()
        if self.filler_name is not None:
            result['fillerName'] = self.filler_name
        if self.finish_time is not None:
            result['finishTime'] = self.finish_time
        if self.prefilled_component_count is not None:
            result['prefilledComponentCount'] = self.prefilled_component_count
        if self.task_status is not None:
            result['taskStatus'] = self.task_status
        if self.total_component_count is not None:
            result['totalComponentCount'] = self.total_component_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('activateTime') is not None:
            self.activate_time = m.get('activateTime')
        if m.get('bizFillTaskId') is not None:
            self.biz_fill_task_id = m.get('bizFillTaskId')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('fillOrder') is not None:
            self.fill_order = m.get('fillOrder')
        if m.get('fillTaskId') is not None:
            self.fill_task_id = m.get('fillTaskId')
        if m.get('fillerId') is not None:
            self.filler_id = m.get('fillerId')
        if m.get('fillerInfo') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataFillTasksFillerInfo()
            self.filler_info = temp_model.from_map(m['fillerInfo'])
        if m.get('fillerName') is not None:
            self.filler_name = m.get('fillerName')
        if m.get('finishTime') is not None:
            self.finish_time = m.get('finishTime')
        if m.get('prefilledComponentCount') is not None:
            self.prefilled_component_count = m.get('prefilledComponentCount')
        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')
        if m.get('totalComponentCount') is not None:
            self.total_component_count = m.get('totalComponentCount')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignDocs(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: int = None,
    ):
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignFlowConfig(TeaModel):
    def __init__(
        self,
        auto_start: bool = None,
        is_ordered_sign: bool = None,
        sign_flow_name: str = None,
    ):
        self.auto_start = auto_start
        self.is_ordered_sign = is_ordered_sign
        self.sign_flow_name = sign_flow_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.auto_start is not None:
            result['autoStart'] = self.auto_start
        if self.is_ordered_sign is not None:
            result['isOrderedSign'] = self.is_ordered_sign
        if self.sign_flow_name is not None:
            result['signFlowName'] = self.sign_flow_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('autoStart') is not None:
            self.auto_start = m.get('autoStart')
        if m.get('isOrderedSign') is not None:
            self.is_ordered_sign = m.get('isOrderedSign')
        if m.get('signFlowName') is not None:
            self.sign_flow_name = m.get('signFlowName')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignFlowInitiator(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
        user_id: str = None,
    ):
        self.company_id = company_id
        self.org_name = org_name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignTasksOrgInfo(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
    ):
        self.company_id = company_id
        self.org_name = org_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignTasksSignerInfo(TeaModel):
    def __init__(
        self,
        psn_mobile: str = None,
        psn_name: str = None,
        user_id: str = None,
    ):
        self.psn_mobile = psn_mobile
        self.psn_name = psn_name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.psn_mobile is not None:
            result['psnMobile'] = self.psn_mobile
        if self.psn_name is not None:
            result['psnName'] = self.psn_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('psnMobile') is not None:
            self.psn_mobile = m.get('psnMobile')
        if m.get('psnName') is not None:
            self.psn_name = m.get('psnName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignTasks(TeaModel):
    def __init__(
        self,
        activate_time: int = None,
        actual_org_seal_type: str = None,
        actual_psn_seal_type: str = None,
        biz_task_id: str = None,
        create_time: int = None,
        finish_time: int = None,
        org_info: QuerySignFlowDetailResponseBodyResultDataSignTasksOrgInfo = None,
        sign_order: int = None,
        sign_task_id: str = None,
        sign_url: str = None,
        signer_info: QuerySignFlowDetailResponseBodyResultDataSignTasksSignerInfo = None,
        signer_type: str = None,
        task_status: str = None,
    ):
        self.activate_time = activate_time
        self.actual_org_seal_type = actual_org_seal_type
        self.actual_psn_seal_type = actual_psn_seal_type
        self.biz_task_id = biz_task_id
        self.create_time = create_time
        self.finish_time = finish_time
        self.org_info = org_info
        self.sign_order = sign_order
        self.sign_task_id = sign_task_id
        self.sign_url = sign_url
        self.signer_info = signer_info
        self.signer_type = signer_type
        self.task_status = task_status

    def validate(self):
        if self.org_info:
            self.org_info.validate()
        if self.signer_info:
            self.signer_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.activate_time is not None:
            result['activateTime'] = self.activate_time
        if self.actual_org_seal_type is not None:
            result['actualOrgSealType'] = self.actual_org_seal_type
        if self.actual_psn_seal_type is not None:
            result['actualPsnSealType'] = self.actual_psn_seal_type
        if self.biz_task_id is not None:
            result['bizTaskId'] = self.biz_task_id
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.finish_time is not None:
            result['finishTime'] = self.finish_time
        if self.org_info is not None:
            result['orgInfo'] = self.org_info.to_map()
        if self.sign_order is not None:
            result['signOrder'] = self.sign_order
        if self.sign_task_id is not None:
            result['signTaskId'] = self.sign_task_id
        if self.sign_url is not None:
            result['signUrl'] = self.sign_url
        if self.signer_info is not None:
            result['signerInfo'] = self.signer_info.to_map()
        if self.signer_type is not None:
            result['signerType'] = self.signer_type
        if self.task_status is not None:
            result['taskStatus'] = self.task_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('activateTime') is not None:
            self.activate_time = m.get('activateTime')
        if m.get('actualOrgSealType') is not None:
            self.actual_org_seal_type = m.get('actualOrgSealType')
        if m.get('actualPsnSealType') is not None:
            self.actual_psn_seal_type = m.get('actualPsnSealType')
        if m.get('bizTaskId') is not None:
            self.biz_task_id = m.get('bizTaskId')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('finishTime') is not None:
            self.finish_time = m.get('finishTime')
        if m.get('orgInfo') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignTasksOrgInfo()
            self.org_info = temp_model.from_map(m['orgInfo'])
        if m.get('signOrder') is not None:
            self.sign_order = m.get('signOrder')
        if m.get('signTaskId') is not None:
            self.sign_task_id = m.get('signTaskId')
        if m.get('signUrl') is not None:
            self.sign_url = m.get('signUrl')
        if m.get('signerInfo') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignTasksSignerInfo()
            self.signer_info = temp_model.from_map(m['signerInfo'])
        if m.get('signerType') is not None:
            self.signer_type = m.get('signerType')
        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignersOrgInfo(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
    ):
        self.company_id = company_id
        self.org_name = org_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfigSignDateConfig(TeaModel):
    def __init__(
        self,
        date_format: str = None,
        show_sign_date: bool = None,
    ):
        self.date_format = date_format
        self.show_sign_date = show_sign_date

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.date_format is not None:
            result['dateFormat'] = self.date_format
        if self.show_sign_date is not None:
            result['showSignDate'] = self.show_sign_date
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dateFormat') is not None:
            self.date_format = m.get('dateFormat')
        if m.get('showSignDate') is not None:
            self.show_sign_date = m.get('showSignDate')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfigSignPositionConfig(TeaModel):
    def __init__(
        self,
        position_page: int = None,
        position_x: float = None,
        position_y: float = None,
    ):
        self.position_page = position_page
        self.position_x = position_x
        self.position_y = position_y

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.position_page is not None:
            result['positionPage'] = self.position_page
        if self.position_x is not None:
            result['positionX'] = self.position_x
        if self.position_y is not None:
            result['positionY'] = self.position_y
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('positionPage') is not None:
            self.position_page = m.get('positionPage')
        if m.get('positionX') is not None:
            self.position_x = m.get('positionX')
        if m.get('positionY') is not None:
            self.position_y = m.get('positionY')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfig(TeaModel):
    def __init__(
        self,
        available_org_seal_types: List[str] = None,
        available_psn_seal_types: List[str] = None,
        cross_page_type: str = None,
        sign_date_config: QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfigSignDateConfig = None,
        sign_position_config: QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfigSignPositionConfig = None,
    ):
        self.available_org_seal_types = available_org_seal_types
        self.available_psn_seal_types = available_psn_seal_types
        self.cross_page_type = cross_page_type
        self.sign_date_config = sign_date_config
        self.sign_position_config = sign_position_config

    def validate(self):
        if self.sign_date_config:
            self.sign_date_config.validate()
        if self.sign_position_config:
            self.sign_position_config.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.available_org_seal_types is not None:
            result['availableOrgSealTypes'] = self.available_org_seal_types
        if self.available_psn_seal_types is not None:
            result['availablePsnSealTypes'] = self.available_psn_seal_types
        if self.cross_page_type is not None:
            result['crossPageType'] = self.cross_page_type
        if self.sign_date_config is not None:
            result['signDateConfig'] = self.sign_date_config.to_map()
        if self.sign_position_config is not None:
            result['signPositionConfig'] = self.sign_position_config.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availableOrgSealTypes') is not None:
            self.available_org_seal_types = m.get('availableOrgSealTypes')
        if m.get('availablePsnSealTypes') is not None:
            self.available_psn_seal_types = m.get('availablePsnSealTypes')
        if m.get('crossPageType') is not None:
            self.cross_page_type = m.get('crossPageType')
        if m.get('signDateConfig') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfigSignDateConfig()
            self.sign_date_config = temp_model.from_map(m['signDateConfig'])
        if m.get('signPositionConfig') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfigSignPositionConfig()
            self.sign_position_config = temp_model.from_map(m['signPositionConfig'])
        return self


class QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfig(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        sign_field_component_config: QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfig = None,
    ):
        self.file_id = file_id
        self.sign_field_component_config = sign_field_component_config

    def validate(self):
        if self.sign_field_component_config:
            self.sign_field_component_config.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.sign_field_component_config is not None:
            result['signFieldComponentConfig'] = self.sign_field_component_config.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('signFieldComponentConfig') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfigSignFieldComponentConfig()
            self.sign_field_component_config = temp_model.from_map(m['signFieldComponentConfig'])
        return self


class QuerySignFlowDetailResponseBodyResultDataSignersSignConfig(TeaModel):
    def __init__(
        self,
        sign_order: int = None,
    ):
        self.sign_order = sign_order

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.sign_order is not None:
            result['signOrder'] = self.sign_order
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('signOrder') is not None:
            self.sign_order = m.get('signOrder')
        return self


class QuerySignFlowDetailResponseBodyResultDataSignersSignerInfo(TeaModel):
    def __init__(
        self,
        psn_mobile: str = None,
        psn_name: str = None,
        user_id: str = None,
    ):
        self.psn_mobile = psn_mobile
        self.psn_name = psn_name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.psn_mobile is not None:
            result['psnMobile'] = self.psn_mobile
        if self.psn_name is not None:
            result['psnName'] = self.psn_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('psnMobile') is not None:
            self.psn_mobile = m.get('psnMobile')
        if m.get('psnName') is not None:
            self.psn_name = m.get('psnName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QuerySignFlowDetailResponseBodyResultDataSigners(TeaModel):
    def __init__(
        self,
        biz_task_id: str = None,
        org_info: QuerySignFlowDetailResponseBodyResultDataSignersOrgInfo = None,
        sign_component_config: List[QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfig] = None,
        sign_config: QuerySignFlowDetailResponseBodyResultDataSignersSignConfig = None,
        signer_info: QuerySignFlowDetailResponseBodyResultDataSignersSignerInfo = None,
        signer_type: str = None,
    ):
        self.biz_task_id = biz_task_id
        self.org_info = org_info
        self.sign_component_config = sign_component_config
        self.sign_config = sign_config
        self.signer_info = signer_info
        self.signer_type = signer_type

    def validate(self):
        if self.org_info:
            self.org_info.validate()
        if self.sign_component_config:
            for k in self.sign_component_config:
                if k:
                    k.validate()
        if self.sign_config:
            self.sign_config.validate()
        if self.signer_info:
            self.signer_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_task_id is not None:
            result['bizTaskId'] = self.biz_task_id
        if self.org_info is not None:
            result['orgInfo'] = self.org_info.to_map()
        result['signComponentConfig'] = []
        if self.sign_component_config is not None:
            for k in self.sign_component_config:
                result['signComponentConfig'].append(k.to_map() if k else None)
        if self.sign_config is not None:
            result['signConfig'] = self.sign_config.to_map()
        if self.signer_info is not None:
            result['signerInfo'] = self.signer_info.to_map()
        if self.signer_type is not None:
            result['signerType'] = self.signer_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizTaskId') is not None:
            self.biz_task_id = m.get('bizTaskId')
        if m.get('orgInfo') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignersOrgInfo()
            self.org_info = temp_model.from_map(m['orgInfo'])
        self.sign_component_config = []
        if m.get('signComponentConfig') is not None:
            for k in m.get('signComponentConfig'):
                temp_model = QuerySignFlowDetailResponseBodyResultDataSignersSignComponentConfig()
                self.sign_component_config.append(temp_model.from_map(k))
        if m.get('signConfig') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignersSignConfig()
            self.sign_config = temp_model.from_map(m['signConfig'])
        if m.get('signerInfo') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignersSignerInfo()
            self.signer_info = temp_model.from_map(m['signerInfo'])
        if m.get('signerType') is not None:
            self.signer_type = m.get('signerType')
        return self


class QuerySignFlowDetailResponseBodyResultDataTemplateInfo(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        company_name: str = None,
        template_id: str = None,
        template_name: str = None,
        version_id: str = None,
    ):
        # 模板所属主体 ID。
        self.company_id = company_id
        # 发起时主体名称快照。
        self.company_name = company_name
        # 模板 ID。
        self.template_id = template_id
        # 发起时模板名称快照。
        self.template_name = template_name
        # 本次锁定版本 ID。
        self.version_id = version_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.company_name is not None:
            result['companyName'] = self.company_name
        if self.template_id is not None:
            result['templateId'] = self.template_id
        if self.template_name is not None:
            result['templateName'] = self.template_name
        if self.version_id is not None:
            result['versionId'] = self.version_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('companyName') is not None:
            self.company_name = m.get('companyName')
        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')
        if m.get('templateName') is not None:
            self.template_name = m.get('templateName')
        if m.get('versionId') is not None:
            self.version_id = m.get('versionId')
        return self


class QuerySignFlowDetailResponseBodyResultData(TeaModel):
    def __init__(
        self,
        biz_flow_id: str = None,
        create_time: int = None,
        fill_tasks: List[QuerySignFlowDetailResponseBodyResultDataFillTasks] = None,
        finish_time: int = None,
        flow_type: str = None,
        initiate_url: str = None,
        sign_docs: List[QuerySignFlowDetailResponseBodyResultDataSignDocs] = None,
        sign_flow_config: QuerySignFlowDetailResponseBodyResultDataSignFlowConfig = None,
        sign_flow_id: str = None,
        sign_flow_initiator: QuerySignFlowDetailResponseBodyResultDataSignFlowInitiator = None,
        sign_flow_status: str = None,
        sign_tasks: List[QuerySignFlowDetailResponseBodyResultDataSignTasks] = None,
        signers: List[QuerySignFlowDetailResponseBodyResultDataSigners] = None,
        start_time: int = None,
        template_info: QuerySignFlowDetailResponseBodyResultDataTemplateInfo = None,
    ):
        self.biz_flow_id = biz_flow_id
        self.create_time = create_time
        self.fill_tasks = fill_tasks
        self.finish_time = finish_time
        # 流程类型：TEMPLATE / NORMAL。
        self.flow_type = flow_type
        self.initiate_url = initiate_url
        self.sign_docs = sign_docs
        self.sign_flow_config = sign_flow_config
        self.sign_flow_id = sign_flow_id
        self.sign_flow_initiator = sign_flow_initiator
        self.sign_flow_status = sign_flow_status
        self.sign_tasks = sign_tasks
        self.signers = signers
        self.start_time = start_time
        self.template_info = template_info

    def validate(self):
        if self.fill_tasks:
            for k in self.fill_tasks:
                if k:
                    k.validate()
        if self.sign_docs:
            for k in self.sign_docs:
                if k:
                    k.validate()
        if self.sign_flow_config:
            self.sign_flow_config.validate()
        if self.sign_flow_initiator:
            self.sign_flow_initiator.validate()
        if self.sign_tasks:
            for k in self.sign_tasks:
                if k:
                    k.validate()
        if self.signers:
            for k in self.signers:
                if k:
                    k.validate()
        if self.template_info:
            self.template_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.create_time is not None:
            result['createTime'] = self.create_time
        result['fillTasks'] = []
        if self.fill_tasks is not None:
            for k in self.fill_tasks:
                result['fillTasks'].append(k.to_map() if k else None)
        if self.finish_time is not None:
            result['finishTime'] = self.finish_time
        if self.flow_type is not None:
            result['flowType'] = self.flow_type
        if self.initiate_url is not None:
            result['initiateUrl'] = self.initiate_url
        result['signDocs'] = []
        if self.sign_docs is not None:
            for k in self.sign_docs:
                result['signDocs'].append(k.to_map() if k else None)
        if self.sign_flow_config is not None:
            result['signFlowConfig'] = self.sign_flow_config.to_map()
        if self.sign_flow_id is not None:
            result['signFlowId'] = self.sign_flow_id
        if self.sign_flow_initiator is not None:
            result['signFlowInitiator'] = self.sign_flow_initiator.to_map()
        if self.sign_flow_status is not None:
            result['signFlowStatus'] = self.sign_flow_status
        result['signTasks'] = []
        if self.sign_tasks is not None:
            for k in self.sign_tasks:
                result['signTasks'].append(k.to_map() if k else None)
        result['signers'] = []
        if self.signers is not None:
            for k in self.signers:
                result['signers'].append(k.to_map() if k else None)
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.template_info is not None:
            result['templateInfo'] = self.template_info.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        self.fill_tasks = []
        if m.get('fillTasks') is not None:
            for k in m.get('fillTasks'):
                temp_model = QuerySignFlowDetailResponseBodyResultDataFillTasks()
                self.fill_tasks.append(temp_model.from_map(k))
        if m.get('finishTime') is not None:
            self.finish_time = m.get('finishTime')
        if m.get('flowType') is not None:
            self.flow_type = m.get('flowType')
        if m.get('initiateUrl') is not None:
            self.initiate_url = m.get('initiateUrl')
        self.sign_docs = []
        if m.get('signDocs') is not None:
            for k in m.get('signDocs'):
                temp_model = QuerySignFlowDetailResponseBodyResultDataSignDocs()
                self.sign_docs.append(temp_model.from_map(k))
        if m.get('signFlowConfig') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignFlowConfig()
            self.sign_flow_config = temp_model.from_map(m['signFlowConfig'])
        if m.get('signFlowId') is not None:
            self.sign_flow_id = m.get('signFlowId')
        if m.get('signFlowInitiator') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataSignFlowInitiator()
            self.sign_flow_initiator = temp_model.from_map(m['signFlowInitiator'])
        if m.get('signFlowStatus') is not None:
            self.sign_flow_status = m.get('signFlowStatus')
        self.sign_tasks = []
        if m.get('signTasks') is not None:
            for k in m.get('signTasks'):
                temp_model = QuerySignFlowDetailResponseBodyResultDataSignTasks()
                self.sign_tasks.append(temp_model.from_map(k))
        self.signers = []
        if m.get('signers') is not None:
            for k in m.get('signers'):
                temp_model = QuerySignFlowDetailResponseBodyResultDataSigners()
                self.signers.append(temp_model.from_map(k))
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('templateInfo') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultDataTemplateInfo()
            self.template_info = temp_model.from_map(m['templateInfo'])
        return self


class QuerySignFlowDetailResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QuerySignFlowDetailResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QuerySignFlowDetailResponseBody(TeaModel):
    def __init__(
        self,
        result: QuerySignFlowDetailResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QuerySignFlowDetailResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QuerySignFlowDetailResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QuerySignFlowDetailResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QuerySignFlowDetailResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QuerySignTaskHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QuerySignTaskRequest(TeaModel):
    def __init__(
        self,
        biz_flow_id: str = None,
        request_id: str = None,
        sign_flow_id: str = None,
    ):
        self.biz_flow_id = biz_flow_id
        self.request_id = request_id
        self.sign_flow_id = sign_flow_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.sign_flow_id is not None:
            result['signFlowId'] = self.sign_flow_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('signFlowId') is not None:
            self.sign_flow_id = m.get('signFlowId')
        return self


class QuerySignTaskResponseBodyResultDataSignTasksOrgInfo(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
    ):
        self.company_id = company_id
        self.org_name = org_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        return self


class QuerySignTaskResponseBodyResultDataSignTasksSignerInfo(TeaModel):
    def __init__(
        self,
        psn_mobile: str = None,
        psn_name: str = None,
        user_id: str = None,
    ):
        self.psn_mobile = psn_mobile
        self.psn_name = psn_name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.psn_mobile is not None:
            result['psnMobile'] = self.psn_mobile
        if self.psn_name is not None:
            result['psnName'] = self.psn_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('psnMobile') is not None:
            self.psn_mobile = m.get('psnMobile')
        if m.get('psnName') is not None:
            self.psn_name = m.get('psnName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QuerySignTaskResponseBodyResultDataSignTasks(TeaModel):
    def __init__(
        self,
        activate_time: int = None,
        actual_org_seal_type: str = None,
        actual_psn_seal_type: str = None,
        biz_task_id: str = None,
        create_time: int = None,
        finish_time: int = None,
        org_info: QuerySignTaskResponseBodyResultDataSignTasksOrgInfo = None,
        sign_order: int = None,
        sign_task_id: str = None,
        sign_url: str = None,
        signer_info: QuerySignTaskResponseBodyResultDataSignTasksSignerInfo = None,
        signer_type: str = None,
        task_status: str = None,
    ):
        self.activate_time = activate_time
        self.actual_org_seal_type = actual_org_seal_type
        self.actual_psn_seal_type = actual_psn_seal_type
        self.biz_task_id = biz_task_id
        self.create_time = create_time
        self.finish_time = finish_time
        self.org_info = org_info
        self.sign_order = sign_order
        self.sign_task_id = sign_task_id
        self.sign_url = sign_url
        self.signer_info = signer_info
        self.signer_type = signer_type
        self.task_status = task_status

    def validate(self):
        if self.org_info:
            self.org_info.validate()
        if self.signer_info:
            self.signer_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.activate_time is not None:
            result['activateTime'] = self.activate_time
        if self.actual_org_seal_type is not None:
            result['actualOrgSealType'] = self.actual_org_seal_type
        if self.actual_psn_seal_type is not None:
            result['actualPsnSealType'] = self.actual_psn_seal_type
        if self.biz_task_id is not None:
            result['bizTaskId'] = self.biz_task_id
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.finish_time is not None:
            result['finishTime'] = self.finish_time
        if self.org_info is not None:
            result['orgInfo'] = self.org_info.to_map()
        if self.sign_order is not None:
            result['signOrder'] = self.sign_order
        if self.sign_task_id is not None:
            result['signTaskId'] = self.sign_task_id
        if self.sign_url is not None:
            result['signUrl'] = self.sign_url
        if self.signer_info is not None:
            result['signerInfo'] = self.signer_info.to_map()
        if self.signer_type is not None:
            result['signerType'] = self.signer_type
        if self.task_status is not None:
            result['taskStatus'] = self.task_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('activateTime') is not None:
            self.activate_time = m.get('activateTime')
        if m.get('actualOrgSealType') is not None:
            self.actual_org_seal_type = m.get('actualOrgSealType')
        if m.get('actualPsnSealType') is not None:
            self.actual_psn_seal_type = m.get('actualPsnSealType')
        if m.get('bizTaskId') is not None:
            self.biz_task_id = m.get('bizTaskId')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('finishTime') is not None:
            self.finish_time = m.get('finishTime')
        if m.get('orgInfo') is not None:
            temp_model = QuerySignTaskResponseBodyResultDataSignTasksOrgInfo()
            self.org_info = temp_model.from_map(m['orgInfo'])
        if m.get('signOrder') is not None:
            self.sign_order = m.get('signOrder')
        if m.get('signTaskId') is not None:
            self.sign_task_id = m.get('signTaskId')
        if m.get('signUrl') is not None:
            self.sign_url = m.get('signUrl')
        if m.get('signerInfo') is not None:
            temp_model = QuerySignTaskResponseBodyResultDataSignTasksSignerInfo()
            self.signer_info = temp_model.from_map(m['signerInfo'])
        if m.get('signerType') is not None:
            self.signer_type = m.get('signerType')
        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')
        return self


class QuerySignTaskResponseBodyResultData(TeaModel):
    def __init__(
        self,
        biz_flow_id: str = None,
        sign_flow_id: str = None,
        sign_flow_status: str = None,
        sign_tasks: List[QuerySignTaskResponseBodyResultDataSignTasks] = None,
    ):
        self.biz_flow_id = biz_flow_id
        self.sign_flow_id = sign_flow_id
        self.sign_flow_status = sign_flow_status
        self.sign_tasks = sign_tasks

    def validate(self):
        if self.sign_tasks:
            for k in self.sign_tasks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_flow_id is not None:
            result['bizFlowId'] = self.biz_flow_id
        if self.sign_flow_id is not None:
            result['signFlowId'] = self.sign_flow_id
        if self.sign_flow_status is not None:
            result['signFlowStatus'] = self.sign_flow_status
        result['signTasks'] = []
        if self.sign_tasks is not None:
            for k in self.sign_tasks:
                result['signTasks'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizFlowId') is not None:
            self.biz_flow_id = m.get('bizFlowId')
        if m.get('signFlowId') is not None:
            self.sign_flow_id = m.get('signFlowId')
        if m.get('signFlowStatus') is not None:
            self.sign_flow_status = m.get('signFlowStatus')
        self.sign_tasks = []
        if m.get('signTasks') is not None:
            for k in m.get('signTasks'):
                temp_model = QuerySignTaskResponseBodyResultDataSignTasks()
                self.sign_tasks.append(temp_model.from_map(k))
        return self


class QuerySignTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QuerySignTaskResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QuerySignTaskResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QuerySignTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: QuerySignTaskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QuerySignTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QuerySignTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QuerySignTaskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QuerySignTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QuerySubjectPublicRiskRequest(TeaModel):
    def __init__(
        self,
        biz_id: str = None,
        company_id: str = None,
        contract_amount: int = None,
        contract_type: str = None,
        corp_id: str = None,
        credit_code: str = None,
        from_: str = None,
        registration_number: str = None,
        staff_id: str = None,
        subject_name: str = None,
    ):
        self.biz_id = biz_id
        self.company_id = company_id
        self.contract_amount = contract_amount
        self.contract_type = contract_type
        # This parameter is required.
        self.corp_id = corp_id
        self.credit_code = credit_code
        self.from_ = from_
        self.registration_number = registration_number
        # This parameter is required.
        self.staff_id = staff_id
        self.subject_name = subject_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_id is not None:
            result['bizId'] = self.biz_id
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.contract_amount is not None:
            result['contractAmount'] = self.contract_amount
        if self.contract_type is not None:
            result['contractType'] = self.contract_type
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.credit_code is not None:
            result['creditCode'] = self.credit_code
        if self.from_ is not None:
            result['from'] = self.from_
        if self.registration_number is not None:
            result['registrationNumber'] = self.registration_number
        if self.staff_id is not None:
            result['staffId'] = self.staff_id
        if self.subject_name is not None:
            result['subjectName'] = self.subject_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizId') is not None:
            self.biz_id = m.get('bizId')
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('contractAmount') is not None:
            self.contract_amount = m.get('contractAmount')
        if m.get('contractType') is not None:
            self.contract_type = m.get('contractType')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('creditCode') is not None:
            self.credit_code = m.get('creditCode')
        if m.get('from') is not None:
            self.from_ = m.get('from')
        if m.get('registrationNumber') is not None:
            self.registration_number = m.get('registrationNumber')
        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')
        if m.get('subjectName') is not None:
            self.subject_name = m.get('subjectName')
        return self


class QuerySubjectPublicRiskResponseBodyResultCompanyInfo(TeaModel):
    def __init__(
        self,
        bank_account_name: str = None,
        bank_account_number: str = None,
        bank_name: str = None,
        company_name: str = None,
        credit_code: str = None,
        legal_person_name: str = None,
        phone_number: str = None,
        reg_location: str = None,
        remark: str = None,
        tax_number: str = None,
    ):
        self.bank_account_name = bank_account_name
        self.bank_account_number = bank_account_number
        self.bank_name = bank_name
        self.company_name = company_name
        self.credit_code = credit_code
        self.legal_person_name = legal_person_name
        self.phone_number = phone_number
        self.reg_location = reg_location
        self.remark = remark
        self.tax_number = tax_number

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bank_account_name is not None:
            result['bankAccountName'] = self.bank_account_name
        if self.bank_account_number is not None:
            result['bankAccountNumber'] = self.bank_account_number
        if self.bank_name is not None:
            result['bankName'] = self.bank_name
        if self.company_name is not None:
            result['companyName'] = self.company_name
        if self.credit_code is not None:
            result['creditCode'] = self.credit_code
        if self.legal_person_name is not None:
            result['legalPersonName'] = self.legal_person_name
        if self.phone_number is not None:
            result['phoneNumber'] = self.phone_number
        if self.reg_location is not None:
            result['regLocation'] = self.reg_location
        if self.remark is not None:
            result['remark'] = self.remark
        if self.tax_number is not None:
            result['taxNumber'] = self.tax_number
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bankAccountName') is not None:
            self.bank_account_name = m.get('bankAccountName')
        if m.get('bankAccountNumber') is not None:
            self.bank_account_number = m.get('bankAccountNumber')
        if m.get('bankName') is not None:
            self.bank_name = m.get('bankName')
        if m.get('companyName') is not None:
            self.company_name = m.get('companyName')
        if m.get('creditCode') is not None:
            self.credit_code = m.get('creditCode')
        if m.get('legalPersonName') is not None:
            self.legal_person_name = m.get('legalPersonName')
        if m.get('phoneNumber') is not None:
            self.phone_number = m.get('phoneNumber')
        if m.get('regLocation') is not None:
            self.reg_location = m.get('regLocation')
        if m.get('remark') is not None:
            self.remark = m.get('remark')
        if m.get('taxNumber') is not None:
            self.tax_number = m.get('taxNumber')
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishmentColumns(TeaModel):
    def __init__(
        self,
        column_name: str = None,
        column_type: str = None,
        is_date: bool = None,
    ):
        self.column_name = column_name
        self.column_type = column_type
        self.is_date = is_date

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.column_name is not None:
            result['columnName'] = self.column_name
        if self.column_type is not None:
            result['columnType'] = self.column_type
        if self.is_date is not None:
            result['isDate'] = self.is_date
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('columnName') is not None:
            self.column_name = m.get('columnName')
        if m.get('columnType') is not None:
            self.column_type = m.get('columnType')
        if m.get('isDate') is not None:
            self.is_date = m.get('isDate')
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishmentItems(TeaModel):
    def __init__(
        self,
        content: str = None,
        decision_date: str = None,
        department_name: str = None,
        punish_number: str = None,
        reason: str = None,
    ):
        self.content = content
        self.decision_date = decision_date
        self.department_name = department_name
        self.punish_number = punish_number
        self.reason = reason

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.content is not None:
            result['content'] = self.content
        if self.decision_date is not None:
            result['decisionDate'] = self.decision_date
        if self.department_name is not None:
            result['departmentName'] = self.department_name
        if self.punish_number is not None:
            result['punishNumber'] = self.punish_number
        if self.reason is not None:
            result['reason'] = self.reason
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')
        if m.get('decisionDate') is not None:
            self.decision_date = m.get('decisionDate')
        if m.get('departmentName') is not None:
            self.department_name = m.get('departmentName')
        if m.get('punishNumber') is not None:
            self.punish_number = m.get('punishNumber')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishment(TeaModel):
    def __init__(
        self,
        columns: List[QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishmentColumns] = None,
        items: List[QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishmentItems] = None,
        notice_text: str = None,
        sub_risk_name: str = None,
        sub_risk_number: int = None,
        sub_risk_type: str = None,
    ):
        self.columns = columns
        self.items = items
        self.notice_text = notice_text
        self.sub_risk_name = sub_risk_name
        self.sub_risk_number = sub_risk_number
        self.sub_risk_type = sub_risk_type

    def validate(self):
        if self.columns:
            for k in self.columns:
                if k:
                    k.validate()
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['columns'] = []
        if self.columns is not None:
            for k in self.columns:
                result['columns'].append(k.to_map() if k else None)
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.notice_text is not None:
            result['noticeText'] = self.notice_text
        if self.sub_risk_name is not None:
            result['subRiskName'] = self.sub_risk_name
        if self.sub_risk_number is not None:
            result['subRiskNumber'] = self.sub_risk_number
        if self.sub_risk_type is not None:
            result['subRiskType'] = self.sub_risk_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.columns = []
        if m.get('columns') is not None:
            for k in m.get('columns'):
                temp_model = QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishmentColumns()
                self.columns.append(temp_model.from_map(k))
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishmentItems()
                self.items.append(temp_model.from_map(k))
        if m.get('noticeText') is not None:
            self.notice_text = m.get('noticeText')
        if m.get('subRiskName') is not None:
            self.sub_risk_name = m.get('subRiskName')
        if m.get('subRiskNumber') is not None:
            self.sub_risk_number = m.get('subRiskNumber')
        if m.get('subRiskType') is not None:
            self.sub_risk_type = m.get('subRiskType')
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisks(TeaModel):
    def __init__(
        self,
        administrative_punishment: QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishment = None,
    ):
        self.administrative_punishment = administrative_punishment

    def validate(self):
        if self.administrative_punishment:
            self.administrative_punishment.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.administrative_punishment is not None:
            result['administrative_punishment'] = self.administrative_punishment.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('administrative_punishment') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisksAdministrativePunishment()
            self.administrative_punishment = temp_model.from_map(m['administrative_punishment'])
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksBusinessRisk(TeaModel):
    def __init__(
        self,
        risk_name: str = None,
        risk_number: int = None,
        risk_type: str = None,
        sub_risk_types: List[str] = None,
        sub_risks: QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisks = None,
    ):
        self.risk_name = risk_name
        self.risk_number = risk_number
        self.risk_type = risk_type
        self.sub_risk_types = sub_risk_types
        self.sub_risks = sub_risks

    def validate(self):
        if self.sub_risks:
            self.sub_risks.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.risk_name is not None:
            result['riskName'] = self.risk_name
        if self.risk_number is not None:
            result['riskNumber'] = self.risk_number
        if self.risk_type is not None:
            result['riskType'] = self.risk_type
        if self.sub_risk_types is not None:
            result['subRiskTypes'] = self.sub_risk_types
        if self.sub_risks is not None:
            result['subRisks'] = self.sub_risks.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('riskName') is not None:
            self.risk_name = m.get('riskName')
        if m.get('riskNumber') is not None:
            self.risk_number = m.get('riskNumber')
        if m.get('riskType') is not None:
            self.risk_type = m.get('riskType')
        if m.get('subRiskTypes') is not None:
            self.sub_risk_types = m.get('subRiskTypes')
        if m.get('subRisks') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResultRisksBusinessRiskSubRisks()
            self.sub_risks = temp_model.from_map(m['subRisks'])
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncementColumns(TeaModel):
    def __init__(
        self,
        column_name: str = None,
        column_type: str = None,
        is_date: bool = None,
    ):
        self.column_name = column_name
        self.column_type = column_type
        self.is_date = is_date

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.column_name is not None:
            result['columnName'] = self.column_name
        if self.column_type is not None:
            result['columnType'] = self.column_type
        if self.is_date is not None:
            result['isDate'] = self.is_date
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('columnName') is not None:
            self.column_name = m.get('columnName')
        if m.get('columnType') is not None:
            self.column_type = m.get('columnType')
        if m.get('isDate') is not None:
            self.is_date = m.get('isDate')
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncementItems(TeaModel):
    def __init__(
        self,
        case_no: str = None,
        case_reason: str = None,
        court: str = None,
        start_date: str = None,
    ):
        self.case_no = case_no
        self.case_reason = case_reason
        self.court = court
        self.start_date = start_date

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.case_no is not None:
            result['caseNo'] = self.case_no
        if self.case_reason is not None:
            result['caseReason'] = self.case_reason
        if self.court is not None:
            result['court'] = self.court
        if self.start_date is not None:
            result['startDate'] = self.start_date
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('caseNo') is not None:
            self.case_no = m.get('caseNo')
        if m.get('caseReason') is not None:
            self.case_reason = m.get('caseReason')
        if m.get('court') is not None:
            self.court = m.get('court')
        if m.get('startDate') is not None:
            self.start_date = m.get('startDate')
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncement(TeaModel):
    def __init__(
        self,
        columns: List[QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncementColumns] = None,
        items: List[QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncementItems] = None,
        notice_text: str = None,
        sub_risk_name: str = None,
        sub_risk_number: int = None,
        sub_risk_type: str = None,
    ):
        self.columns = columns
        self.items = items
        self.notice_text = notice_text
        self.sub_risk_name = sub_risk_name
        self.sub_risk_number = sub_risk_number
        self.sub_risk_type = sub_risk_type

    def validate(self):
        if self.columns:
            for k in self.columns:
                if k:
                    k.validate()
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['columns'] = []
        if self.columns is not None:
            for k in self.columns:
                result['columns'].append(k.to_map() if k else None)
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.notice_text is not None:
            result['noticeText'] = self.notice_text
        if self.sub_risk_name is not None:
            result['subRiskName'] = self.sub_risk_name
        if self.sub_risk_number is not None:
            result['subRiskNumber'] = self.sub_risk_number
        if self.sub_risk_type is not None:
            result['subRiskType'] = self.sub_risk_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.columns = []
        if m.get('columns') is not None:
            for k in m.get('columns'):
                temp_model = QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncementColumns()
                self.columns.append(temp_model.from_map(k))
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncementItems()
                self.items.append(temp_model.from_map(k))
        if m.get('noticeText') is not None:
            self.notice_text = m.get('noticeText')
        if m.get('subRiskName') is not None:
            self.sub_risk_name = m.get('subRiskName')
        if m.get('subRiskNumber') is not None:
            self.sub_risk_number = m.get('subRiskNumber')
        if m.get('subRiskType') is not None:
            self.sub_risk_type = m.get('subRiskType')
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisks(TeaModel):
    def __init__(
        self,
        court_opening_announcement: QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncement = None,
    ):
        self.court_opening_announcement = court_opening_announcement

    def validate(self):
        if self.court_opening_announcement:
            self.court_opening_announcement.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.court_opening_announcement is not None:
            result['court_opening_announcement'] = self.court_opening_announcement.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('court_opening_announcement') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisksCourtOpeningAnnouncement()
            self.court_opening_announcement = temp_model.from_map(m['court_opening_announcement'])
        return self


class QuerySubjectPublicRiskResponseBodyResultRisksJusticeRisk(TeaModel):
    def __init__(
        self,
        risk_name: str = None,
        risk_number: int = None,
        risk_type: str = None,
        sub_risk_types: List[str] = None,
        sub_risks: QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisks = None,
    ):
        self.risk_name = risk_name
        self.risk_number = risk_number
        self.risk_type = risk_type
        self.sub_risk_types = sub_risk_types
        self.sub_risks = sub_risks

    def validate(self):
        if self.sub_risks:
            self.sub_risks.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.risk_name is not None:
            result['riskName'] = self.risk_name
        if self.risk_number is not None:
            result['riskNumber'] = self.risk_number
        if self.risk_type is not None:
            result['riskType'] = self.risk_type
        if self.sub_risk_types is not None:
            result['subRiskTypes'] = self.sub_risk_types
        if self.sub_risks is not None:
            result['subRisks'] = self.sub_risks.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('riskName') is not None:
            self.risk_name = m.get('riskName')
        if m.get('riskNumber') is not None:
            self.risk_number = m.get('riskNumber')
        if m.get('riskType') is not None:
            self.risk_type = m.get('riskType')
        if m.get('subRiskTypes') is not None:
            self.sub_risk_types = m.get('subRiskTypes')
        if m.get('subRisks') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResultRisksJusticeRiskSubRisks()
            self.sub_risks = temp_model.from_map(m['subRisks'])
        return self


class QuerySubjectPublicRiskResponseBodyResultRisks(TeaModel):
    def __init__(
        self,
        business_risk: QuerySubjectPublicRiskResponseBodyResultRisksBusinessRisk = None,
        justice_risk: QuerySubjectPublicRiskResponseBodyResultRisksJusticeRisk = None,
    ):
        self.business_risk = business_risk
        self.justice_risk = justice_risk

    def validate(self):
        if self.business_risk:
            self.business_risk.validate()
        if self.justice_risk:
            self.justice_risk.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.business_risk is not None:
            result['business_risk'] = self.business_risk.to_map()
        if self.justice_risk is not None:
            result['justice_risk'] = self.justice_risk.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('business_risk') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResultRisksBusinessRisk()
            self.business_risk = temp_model.from_map(m['business_risk'])
        if m.get('justice_risk') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResultRisksJusticeRisk()
            self.justice_risk = temp_model.from_map(m['justice_risk'])
        return self


class QuerySubjectPublicRiskResponseBodyResult(TeaModel):
    def __init__(
        self,
        ai_risk_summary: str = None,
        ai_sample_risk_count: int = None,
        ai_summary_status: str = None,
        biz_id: str = None,
        company_info: QuerySubjectPublicRiskResponseBodyResultCompanyInfo = None,
        data_status: str = None,
        data_updated_at: int = None,
        free_benefit_rest_enough: bool = None,
        risk_types: List[str] = None,
        risks: QuerySubjectPublicRiskResponseBodyResultRisks = None,
        subject_exist: bool = None,
        total_risk_number: int = None,
    ):
        self.ai_risk_summary = ai_risk_summary
        self.ai_sample_risk_count = ai_sample_risk_count
        self.ai_summary_status = ai_summary_status
        self.biz_id = biz_id
        self.company_info = company_info
        self.data_status = data_status
        self.data_updated_at = data_updated_at
        self.free_benefit_rest_enough = free_benefit_rest_enough
        self.risk_types = risk_types
        self.risks = risks
        self.subject_exist = subject_exist
        self.total_risk_number = total_risk_number

    def validate(self):
        if self.company_info:
            self.company_info.validate()
        if self.risks:
            self.risks.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.ai_risk_summary is not None:
            result['aiRiskSummary'] = self.ai_risk_summary
        if self.ai_sample_risk_count is not None:
            result['aiSampleRiskCount'] = self.ai_sample_risk_count
        if self.ai_summary_status is not None:
            result['aiSummaryStatus'] = self.ai_summary_status
        if self.biz_id is not None:
            result['bizId'] = self.biz_id
        if self.company_info is not None:
            result['companyInfo'] = self.company_info.to_map()
        if self.data_status is not None:
            result['dataStatus'] = self.data_status
        if self.data_updated_at is not None:
            result['dataUpdatedAt'] = self.data_updated_at
        if self.free_benefit_rest_enough is not None:
            result['freeBenefitRestEnough'] = self.free_benefit_rest_enough
        if self.risk_types is not None:
            result['riskTypes'] = self.risk_types
        if self.risks is not None:
            result['risks'] = self.risks.to_map()
        if self.subject_exist is not None:
            result['subjectExist'] = self.subject_exist
        if self.total_risk_number is not None:
            result['totalRiskNumber'] = self.total_risk_number
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiRiskSummary') is not None:
            self.ai_risk_summary = m.get('aiRiskSummary')
        if m.get('aiSampleRiskCount') is not None:
            self.ai_sample_risk_count = m.get('aiSampleRiskCount')
        if m.get('aiSummaryStatus') is not None:
            self.ai_summary_status = m.get('aiSummaryStatus')
        if m.get('bizId') is not None:
            self.biz_id = m.get('bizId')
        if m.get('companyInfo') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResultCompanyInfo()
            self.company_info = temp_model.from_map(m['companyInfo'])
        if m.get('dataStatus') is not None:
            self.data_status = m.get('dataStatus')
        if m.get('dataUpdatedAt') is not None:
            self.data_updated_at = m.get('dataUpdatedAt')
        if m.get('freeBenefitRestEnough') is not None:
            self.free_benefit_rest_enough = m.get('freeBenefitRestEnough')
        if m.get('riskTypes') is not None:
            self.risk_types = m.get('riskTypes')
        if m.get('risks') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResultRisks()
            self.risks = temp_model.from_map(m['risks'])
        if m.get('subjectExist') is not None:
            self.subject_exist = m.get('subjectExist')
        if m.get('totalRiskNumber') is not None:
            self.total_risk_number = m.get('totalRiskNumber')
        return self


class QuerySubjectPublicRiskResponseBody(TeaModel):
    def __init__(
        self,
        result: QuerySubjectPublicRiskResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QuerySubjectPublicRiskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QuerySubjectPublicRiskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QuerySubjectPublicRiskResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QuerySubjectPublicRiskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryTemplateDetailHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryTemplateDetailRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        request_id: str = None,
        template_id: str = None,
        user_id: str = None,
    ):
        # 企业ID（非必填，未传时从系统参数 orgId 转换获取）
        self.corp_id = corp_id
        # 请求ID（非必填，用于链路追踪。未传时由服务端自动生成）
        self.request_id = request_id
        # 模板 ID。
        # 
        # This parameter is required.
        self.template_id = template_id
        # 操作人userId（非必填，用于日志追踪）
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.template_id is not None:
            result['templateId'] = self.template_id
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QueryTemplateDetailResponseBodyResultDataContractNameRule(TeaModel):
    def __init__(
        self,
        pattern: str = None,
        type: str = None,
    ):
        # 可选规则说明；当前实现不返回内部表达式，该字段通常为空。
        self.pattern = pattern
        # SPECIFIED_AT_USE / PRESET_PATTERN。
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.pattern is not None:
            result['pattern'] = self.pattern
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('pattern') is not None:
            self.pattern = m.get('pattern')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class QueryTemplateDetailResponseBodyResultDataFilesComponents(TeaModel):
    def __init__(
        self,
        component_id: str = None,
        component_name: str = None,
        component_type: str = None,
        default_value: str = None,
        filler_id: str = None,
        required: bool = None,
    ):
        # 模板控件 ID。
        self.component_id = component_id
        # 控件名称。
        self.component_name = component_name
        # 模板实际控件类型。
        self.component_type = component_type
        # 模板默认值。
        self.default_value = default_value
        # 负责该控件的填写方。
        self.filler_id = filler_id
        # 是否必填。
        self.required = required

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.component_id is not None:
            result['componentId'] = self.component_id
        if self.component_name is not None:
            result['componentName'] = self.component_name
        if self.component_type is not None:
            result['componentType'] = self.component_type
        if self.default_value is not None:
            result['defaultValue'] = self.default_value
        if self.filler_id is not None:
            result['fillerId'] = self.filler_id
        if self.required is not None:
            result['required'] = self.required
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('componentId') is not None:
            self.component_id = m.get('componentId')
        if m.get('componentName') is not None:
            self.component_name = m.get('componentName')
        if m.get('componentType') is not None:
            self.component_type = m.get('componentType')
        if m.get('defaultValue') is not None:
            self.default_value = m.get('defaultValue')
        if m.get('fillerId') is not None:
            self.filler_id = m.get('fillerId')
        if m.get('required') is not None:
            self.required = m.get('required')
        return self


class QueryTemplateDetailResponseBodyResultDataFiles(TeaModel):
    def __init__(
        self,
        components: List[QueryTemplateDetailResponseBodyResultDataFilesComponents] = None,
        file_name: str = None,
        file_template_id: str = None,
    ):
        # 可通过接口预填的普通控件。
        self.components = components
        # 不含扩展名的文件名称。
        self.file_name = file_name
        # 文件模板 ID。
        self.file_template_id = file_template_id

    def validate(self):
        if self.components:
            for k in self.components:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['components'] = []
        if self.components is not None:
            for k in self.components:
                result['components'].append(k.to_map() if k else None)
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_template_id is not None:
            result['fileTemplateId'] = self.file_template_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.components = []
        if m.get('components') is not None:
            for k in m.get('components'):
                temp_model = QueryTemplateDetailResponseBodyResultDataFilesComponents()
                self.components.append(temp_model.from_map(k))
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileTemplateId') is not None:
            self.file_template_id = m.get('fileTemplateId')
        return self


class QueryTemplateDetailResponseBodyResultDataFillers(TeaModel):
    def __init__(
        self,
        component_count: int = None,
        fill_order: int = None,
        filler_id: str = None,
        filler_type: str = None,
    ):
        # 负责的普通控件总数。
        self.component_count = component_count
        # 填写顺序。
        self.fill_order = fill_order
        # 填写方 ID。
        self.filler_id = filler_id
        # 填写方类型；历史固定类型统一返回 FIXED_FILLER。
        self.filler_type = filler_type

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.component_count is not None:
            result['componentCount'] = self.component_count
        if self.fill_order is not None:
            result['fillOrder'] = self.fill_order
        if self.filler_id is not None:
            result['fillerId'] = self.filler_id
        if self.filler_type is not None:
            result['fillerType'] = self.filler_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('componentCount') is not None:
            self.component_count = m.get('componentCount')
        if m.get('fillOrder') is not None:
            self.fill_order = m.get('fillOrder')
        if m.get('fillerId') is not None:
            self.filler_id = m.get('fillerId')
        if m.get('fillerType') is not None:
            self.filler_type = m.get('fillerType')
        return self


class QueryTemplateDetailResponseBodyResultDataSignersOrgInfo(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        org_name: str = None,
    ):
        # 固定企业签署方主体 ID，可为空。
        self.company_id = company_id
        # 固定企业签署方名称。
        self.org_name = org_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.org_name is not None:
            result['orgName'] = self.org_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('orgName') is not None:
            self.org_name = m.get('orgName')
        return self


class QueryTemplateDetailResponseBodyResultDataSignersSignerInfo(TeaModel):
    def __init__(
        self,
        psn_mobile: str = None,
        psn_name: str = None,
        user_id: str = None,
    ):
        # 固定签署人或经办人的脱敏手机号。
        self.psn_mobile = psn_mobile
        # 固定签署人或经办人的姓名。
        self.psn_name = psn_name
        # OA 员工 userId，未提供时为空。
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.psn_mobile is not None:
            result['psnMobile'] = self.psn_mobile
        if self.psn_name is not None:
            result['psnName'] = self.psn_name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('psnMobile') is not None:
            self.psn_mobile = m.get('psnMobile')
        if m.get('psnName') is not None:
            self.psn_name = m.get('psnName')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QueryTemplateDetailResponseBodyResultDataSigners(TeaModel):
    def __init__(
        self,
        available_org_seal_types: List[str] = None,
        available_psn_seal_types: List[str] = None,
        org_info: QueryTemplateDetailResponseBodyResultDataSignersOrgInfo = None,
        sign_order: int = None,
        signer_config_type: str = None,
        signer_id: str = None,
        signer_info: QueryTemplateDetailResponseBodyResultDataSignersSignerInfo = None,
        signer_type: str = None,
    ):
        # 模板允许的企业印章类型。
        self.available_org_seal_types = available_org_seal_types
        # 模板允许的个人签名类型。
        self.available_psn_seal_types = available_psn_seal_types
        # 固定企业信息。
        self.org_info = org_info
        # 签署顺序。
        self.sign_order = sign_order
        # FIXED_SIGNER / SPECIFIED_AT_USE。
        self.signer_config_type = signer_config_type
        # 签署方 ID。
        self.signer_id = signer_id
        # 固定个人或经办人信息，手机号脱敏。
        self.signer_info = signer_info
        # PERSONAL / ORGANIZATION。
        self.signer_type = signer_type

    def validate(self):
        if self.org_info:
            self.org_info.validate()
        if self.signer_info:
            self.signer_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.available_org_seal_types is not None:
            result['availableOrgSealTypes'] = self.available_org_seal_types
        if self.available_psn_seal_types is not None:
            result['availablePsnSealTypes'] = self.available_psn_seal_types
        if self.org_info is not None:
            result['orgInfo'] = self.org_info.to_map()
        if self.sign_order is not None:
            result['signOrder'] = self.sign_order
        if self.signer_config_type is not None:
            result['signerConfigType'] = self.signer_config_type
        if self.signer_id is not None:
            result['signerId'] = self.signer_id
        if self.signer_info is not None:
            result['signerInfo'] = self.signer_info.to_map()
        if self.signer_type is not None:
            result['signerType'] = self.signer_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('availableOrgSealTypes') is not None:
            self.available_org_seal_types = m.get('availableOrgSealTypes')
        if m.get('availablePsnSealTypes') is not None:
            self.available_psn_seal_types = m.get('availablePsnSealTypes')
        if m.get('orgInfo') is not None:
            temp_model = QueryTemplateDetailResponseBodyResultDataSignersOrgInfo()
            self.org_info = temp_model.from_map(m['orgInfo'])
        if m.get('signOrder') is not None:
            self.sign_order = m.get('signOrder')
        if m.get('signerConfigType') is not None:
            self.signer_config_type = m.get('signerConfigType')
        if m.get('signerId') is not None:
            self.signer_id = m.get('signerId')
        if m.get('signerInfo') is not None:
            temp_model = QueryTemplateDetailResponseBodyResultDataSignersSignerInfo()
            self.signer_info = temp_model.from_map(m['signerInfo'])
        if m.get('signerType') is not None:
            self.signer_type = m.get('signerType')
        return self


class QueryTemplateDetailResponseBodyResultData(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        company_name: str = None,
        contract_name_rule: QueryTemplateDetailResponseBodyResultDataContractNameRule = None,
        external_data_source_type: str = None,
        file_source_type: str = None,
        files: List[QueryTemplateDetailResponseBodyResultDataFiles] = None,
        fillers: List[QueryTemplateDetailResponseBodyResultDataFillers] = None,
        published_time: int = None,
        signers: List[QueryTemplateDetailResponseBodyResultDataSigners] = None,
        template_id: str = None,
        template_name: str = None,
        template_status: str = None,
        version_id: str = None,
    ):
        # 模板所属主体 ID。
        self.company_id = company_id
        # 模板所属主体名称。
        self.company_name = company_name
        # 合同名称规则。
        self.contract_name_rule = contract_name_rule
        # 专属外部数据源类型，无时为空。
        self.external_data_source_type = external_data_source_type
        # 实际文件来源类型。
        self.file_source_type = file_source_type
        # 文件和普通控件。
        self.files = files
        # 填写方定义。
        self.fillers = fillers
        # 当前发布版本发布时间，毫秒。
        self.published_time = published_time
        # 签署方定义。
        self.signers = signers
        # 模板 ID。
        self.template_id = template_id
        # 模板名称。
        self.template_name = template_name
        # 模板实际状态。
        self.template_status = template_status
        # 当前发布版本 ID，无发布版本时为空。
        self.version_id = version_id

    def validate(self):
        if self.contract_name_rule:
            self.contract_name_rule.validate()
        if self.files:
            for k in self.files:
                if k:
                    k.validate()
        if self.fillers:
            for k in self.fillers:
                if k:
                    k.validate()
        if self.signers:
            for k in self.signers:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.company_name is not None:
            result['companyName'] = self.company_name
        if self.contract_name_rule is not None:
            result['contractNameRule'] = self.contract_name_rule.to_map()
        if self.external_data_source_type is not None:
            result['externalDataSourceType'] = self.external_data_source_type
        if self.file_source_type is not None:
            result['fileSourceType'] = self.file_source_type
        result['files'] = []
        if self.files is not None:
            for k in self.files:
                result['files'].append(k.to_map() if k else None)
        result['fillers'] = []
        if self.fillers is not None:
            for k in self.fillers:
                result['fillers'].append(k.to_map() if k else None)
        if self.published_time is not None:
            result['publishedTime'] = self.published_time
        result['signers'] = []
        if self.signers is not None:
            for k in self.signers:
                result['signers'].append(k.to_map() if k else None)
        if self.template_id is not None:
            result['templateId'] = self.template_id
        if self.template_name is not None:
            result['templateName'] = self.template_name
        if self.template_status is not None:
            result['templateStatus'] = self.template_status
        if self.version_id is not None:
            result['versionId'] = self.version_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('companyName') is not None:
            self.company_name = m.get('companyName')
        if m.get('contractNameRule') is not None:
            temp_model = QueryTemplateDetailResponseBodyResultDataContractNameRule()
            self.contract_name_rule = temp_model.from_map(m['contractNameRule'])
        if m.get('externalDataSourceType') is not None:
            self.external_data_source_type = m.get('externalDataSourceType')
        if m.get('fileSourceType') is not None:
            self.file_source_type = m.get('fileSourceType')
        self.files = []
        if m.get('files') is not None:
            for k in m.get('files'):
                temp_model = QueryTemplateDetailResponseBodyResultDataFiles()
                self.files.append(temp_model.from_map(k))
        self.fillers = []
        if m.get('fillers') is not None:
            for k in m.get('fillers'):
                temp_model = QueryTemplateDetailResponseBodyResultDataFillers()
                self.fillers.append(temp_model.from_map(k))
        if m.get('publishedTime') is not None:
            self.published_time = m.get('publishedTime')
        self.signers = []
        if m.get('signers') is not None:
            for k in m.get('signers'):
                temp_model = QueryTemplateDetailResponseBodyResultDataSigners()
                self.signers.append(temp_model.from_map(k))
        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')
        if m.get('templateName') is not None:
            self.template_name = m.get('templateName')
        if m.get('templateStatus') is not None:
            self.template_status = m.get('templateStatus')
        if m.get('versionId') is not None:
            self.version_id = m.get('versionId')
        return self


class QueryTemplateDetailResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryTemplateDetailResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryTemplateDetailResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryTemplateDetailResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryTemplateDetailResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryTemplateDetailResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryTemplateDetailResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryTemplateDetailResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryTemplateDetailResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryTemplatesHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class QueryTemplatesRequest(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        company_name: str = None,
        corp_id: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        user_id: str = None,
    ):
        # 按模板主体 ID 筛选。
        self.company_id = company_id
        # 按模板主体名称精确筛选。
        self.company_name = company_name
        # 企业ID（非必填，未传时从系统参数 orgId 转换获取）
        self.corp_id = corp_id
        # 页码，默认 1。
        self.page_number = page_number
        # 每页数量，默认 20，范围 1 至 100。
        self.page_size = page_size
        # 请求ID（非必填，用于链路追踪。未传时由服务端自动生成）
        self.request_id = request_id
        # 可选，按该 OA 员工 userId 对应人员的模板可见范围筛选；不传时不按人员筛选。
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.company_name is not None:
            result['companyName'] = self.company_name
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.page_number is not None:
            result['pageNumber'] = self.page_number
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('companyName') is not None:
            self.company_name = m.get('companyName')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QueryTemplatesResponseBodyResultDataList(TeaModel):
    def __init__(
        self,
        company_id: str = None,
        company_name: str = None,
        external_data_source_type: str = None,
        file_source_type: str = None,
        template_id: str = None,
        template_name: str = None,
        template_status: str = None,
        version_id: str = None,
    ):
        # 模板所属主体 ID。
        self.company_id = company_id
        # 模板所属主体名称。
        self.company_name = company_name
        # 专属外部数据源类型，无时为空。
        self.external_data_source_type = external_data_source_type
        # 实际文件来源类型。
        self.file_source_type = file_source_type
        # 模板 ID。
        self.template_id = template_id
        # 模板名称。
        self.template_name = template_name
        # 模板实际状态。
        self.template_status = template_status
        # 当前发布版本 ID，无发布版本时为空。
        self.version_id = version_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.company_id is not None:
            result['companyId'] = self.company_id
        if self.company_name is not None:
            result['companyName'] = self.company_name
        if self.external_data_source_type is not None:
            result['externalDataSourceType'] = self.external_data_source_type
        if self.file_source_type is not None:
            result['fileSourceType'] = self.file_source_type
        if self.template_id is not None:
            result['templateId'] = self.template_id
        if self.template_name is not None:
            result['templateName'] = self.template_name
        if self.template_status is not None:
            result['templateStatus'] = self.template_status
        if self.version_id is not None:
            result['versionId'] = self.version_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('companyId') is not None:
            self.company_id = m.get('companyId')
        if m.get('companyName') is not None:
            self.company_name = m.get('companyName')
        if m.get('externalDataSourceType') is not None:
            self.external_data_source_type = m.get('externalDataSourceType')
        if m.get('fileSourceType') is not None:
            self.file_source_type = m.get('fileSourceType')
        if m.get('templateId') is not None:
            self.template_id = m.get('templateId')
        if m.get('templateName') is not None:
            self.template_name = m.get('templateName')
        if m.get('templateStatus') is not None:
            self.template_status = m.get('templateStatus')
        if m.get('versionId') is not None:
            self.version_id = m.get('versionId')
        return self


class QueryTemplatesResponseBodyResultData(TeaModel):
    def __init__(
        self,
        list: List[QueryTemplatesResponseBodyResultDataList] = None,
        page_number: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # 模板列表。
        self.list = list
        # 当前页码。
        self.page_number = page_number
        # 每页数量。
        self.page_size = page_size
        # 满足查询条件的总数。
        self.total = total

    def validate(self):
        if self.list:
            for k in self.list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['list'] = []
        if self.list is not None:
            for k in self.list:
                result['list'].append(k.to_map() if k else None)
        if self.page_number is not None:
            result['pageNumber'] = self.page_number
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.total is not None:
            result['total'] = self.total
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('list') is not None:
            for k in m.get('list'):
                temp_model = QueryTemplatesResponseBodyResultDataList()
                self.list.append(temp_model.from_map(k))
        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('total') is not None:
            self.total = m.get('total')
        return self


class QueryTemplatesResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: QueryTemplatesResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = QueryTemplatesResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class QueryTemplatesResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryTemplatesResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryTemplatesResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryTemplatesResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryTemplatesResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = QueryTemplatesResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class SearchFileKeywordPositionsHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class SearchFileKeywordPositionsRequest(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        keyword: str = None,
        request_id: str = None,
        space_id: int = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        # This parameter is required.
        self.keyword = keyword
        self.request_id = request_id
        # This parameter is required.
        self.space_id = space_id
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.keyword is not None:
            result['keyword'] = self.keyword
        if self.request_id is not None:
            result['requestId'] = self.request_id
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class SearchFileKeywordPositionsResponseBodyResultDataPositions(TeaModel):
    def __init__(
        self,
        index: int = None,
        position_page: int = None,
        position_x: float = None,
        position_y: float = None,
    ):
        self.index = index
        self.position_page = position_page
        self.position_x = position_x
        self.position_y = position_y

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.index is not None:
            result['index'] = self.index
        if self.position_page is not None:
            result['positionPage'] = self.position_page
        if self.position_x is not None:
            result['positionX'] = self.position_x
        if self.position_y is not None:
            result['positionY'] = self.position_y
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('index') is not None:
            self.index = m.get('index')
        if m.get('positionPage') is not None:
            self.position_page = m.get('positionPage')
        if m.get('positionX') is not None:
            self.position_x = m.get('positionX')
        if m.get('positionY') is not None:
            self.position_y = m.get('positionY')
        return self


class SearchFileKeywordPositionsResponseBodyResultData(TeaModel):
    def __init__(
        self,
        file_id: str = None,
        keyword: str = None,
        positions: List[SearchFileKeywordPositionsResponseBodyResultDataPositions] = None,
        total_count: int = None,
    ):
        self.file_id = file_id
        self.keyword = keyword
        self.positions = positions
        self.total_count = total_count

    def validate(self):
        if self.positions:
            for k in self.positions:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.keyword is not None:
            result['keyword'] = self.keyword
        result['positions'] = []
        if self.positions is not None:
            for k in self.positions:
                result['positions'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('keyword') is not None:
            self.keyword = m.get('keyword')
        self.positions = []
        if m.get('positions') is not None:
            for k in m.get('positions'):
                temp_model = SearchFileKeywordPositionsResponseBodyResultDataPositions()
                self.positions.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class SearchFileKeywordPositionsResponseBodyResult(TeaModel):
    def __init__(
        self,
        data: SearchFileKeywordPositionsResponseBodyResultData = None,
        request_id: str = None,
    ):
        self.data = data
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = SearchFileKeywordPositionsResponseBodyResultData()
            self.data = temp_model.from_map(m['data'])
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class SearchFileKeywordPositionsResponseBody(TeaModel):
    def __init__(
        self,
        result: SearchFileKeywordPositionsResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = SearchFileKeywordPositionsResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class SearchFileKeywordPositionsResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: SearchFileKeywordPositionsResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = SearchFileKeywordPositionsResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class SendContractCardHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class SendContractCardRequestContractInfo(TeaModel):
    def __init__(
        self,
        contract_code: str = None,
        contract_name: str = None,
        create_time: int = None,
        sign_user_name: str = None,
    ):
        self.contract_code = contract_code
        self.contract_name = contract_name
        self.create_time = create_time
        self.sign_user_name = sign_user_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_code is not None:
            result['contractCode'] = self.contract_code
        if self.contract_name is not None:
            result['contractName'] = self.contract_name
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.sign_user_name is not None:
            result['signUserName'] = self.sign_user_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractCode') is not None:
            self.contract_code = m.get('contractCode')
        if m.get('contractName') is not None:
            self.contract_name = m.get('contractName')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('signUserName') is not None:
            self.sign_user_name = m.get('signUserName')
        return self


class SendContractCardRequestReceivers(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        user_id: str = None,
        user_type: str = None,
    ):
        self.corp_id = corp_id
        self.user_id = user_id
        self.user_type = user_type

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.user_id is not None:
            result['userId'] = self.user_id
        if self.user_type is not None:
            result['userType'] = self.user_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        if m.get('userType') is not None:
            self.user_type = m.get('userType')
        return self


class SendContractCardRequestSender(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        user_id: str = None,
        user_type: str = None,
    ):
        self.corp_id = corp_id
        self.user_id = user_id
        self.user_type = user_type

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.user_id is not None:
            result['userId'] = self.user_id
        if self.user_type is not None:
            result['userType'] = self.user_type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        if m.get('userType') is not None:
            self.user_type = m.get('userType')
        return self


class SendContractCardRequest(TeaModel):
    def __init__(
        self,
        card_type: str = None,
        contract_info: SendContractCardRequestContractInfo = None,
        corp_id: str = None,
        extension: Dict[str, str] = None,
        process_instance_id: str = None,
        receive_groups: List[str] = None,
        receivers: List[SendContractCardRequestReceivers] = None,
        sender: SendContractCardRequestSender = None,
        sync_single_chat: bool = None,
    ):
        # This parameter is required.
        self.card_type = card_type
        self.contract_info = contract_info
        # This parameter is required.
        self.corp_id = corp_id
        self.extension = extension
        self.process_instance_id = process_instance_id
        self.receive_groups = receive_groups
        # This parameter is required.
        self.receivers = receivers
        # This parameter is required.
        self.sender = sender
        # This parameter is required.
        self.sync_single_chat = sync_single_chat

    def validate(self):
        if self.contract_info:
            self.contract_info.validate()
        if self.receivers:
            for k in self.receivers:
                if k:
                    k.validate()
        if self.sender:
            self.sender.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.card_type is not None:
            result['cardType'] = self.card_type
        if self.contract_info is not None:
            result['contractInfo'] = self.contract_info.to_map()
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.extension is not None:
            result['extension'] = self.extension
        if self.process_instance_id is not None:
            result['processInstanceId'] = self.process_instance_id
        if self.receive_groups is not None:
            result['receiveGroups'] = self.receive_groups
        result['receivers'] = []
        if self.receivers is not None:
            for k in self.receivers:
                result['receivers'].append(k.to_map() if k else None)
        if self.sender is not None:
            result['sender'] = self.sender.to_map()
        if self.sync_single_chat is not None:
            result['syncSingleChat'] = self.sync_single_chat
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cardType') is not None:
            self.card_type = m.get('cardType')
        if m.get('contractInfo') is not None:
            temp_model = SendContractCardRequestContractInfo()
            self.contract_info = temp_model.from_map(m['contractInfo'])
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('extension') is not None:
            self.extension = m.get('extension')
        if m.get('processInstanceId') is not None:
            self.process_instance_id = m.get('processInstanceId')
        if m.get('receiveGroups') is not None:
            self.receive_groups = m.get('receiveGroups')
        self.receivers = []
        if m.get('receivers') is not None:
            for k in m.get('receivers'):
                temp_model = SendContractCardRequestReceivers()
                self.receivers.append(temp_model.from_map(k))
        if m.get('sender') is not None:
            temp_model = SendContractCardRequestSender()
            self.sender = temp_model.from_map(m['sender'])
        if m.get('syncSingleChat') is not None:
            self.sync_single_chat = m.get('syncSingleChat')
        return self


class SendContractCardResponseBody(TeaModel):
    def __init__(
        self,
        success: bool = None,
    ):
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class SendContractCardResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: SendContractCardResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = SendContractCardResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class SyncSignEventHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class SyncSignEventRequestSignFileList(TeaModel):
    def __init__(
        self,
        file_download_url: str = None,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        file_type: str = None,
        space_id: str = None,
    ):
        self.file_download_url = file_download_url
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.file_type = file_type
        self.space_id = space_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_download_url is not None:
            result['fileDownloadUrl'] = self.file_download_url
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.file_type is not None:
            result['fileType'] = self.file_type
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('fileDownloadUrl') is not None:
            self.file_download_url = m.get('fileDownloadUrl')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('fileType') is not None:
            self.file_type = m.get('fileType')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        return self


class SyncSignEventRequest(TeaModel):
    def __init__(
        self,
        contract_biz_id: str = None,
        corp_id: str = None,
        ext_info: Dict[str, str] = None,
        seal_type: List[str] = None,
        sign_date: int = None,
        sign_file_list: List[SyncSignEventRequestSignFileList] = None,
        staff_id: str = None,
    ):
        self.contract_biz_id = contract_biz_id
        self.corp_id = corp_id
        self.ext_info = ext_info
        self.seal_type = seal_type
        self.sign_date = sign_date
        self.sign_file_list = sign_file_list
        self.staff_id = staff_id

    def validate(self):
        if self.sign_file_list:
            for k in self.sign_file_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_biz_id is not None:
            result['contractBizId'] = self.contract_biz_id
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.ext_info is not None:
            result['extInfo'] = self.ext_info
        if self.seal_type is not None:
            result['sealType'] = self.seal_type
        if self.sign_date is not None:
            result['signDate'] = self.sign_date
        result['signFileList'] = []
        if self.sign_file_list is not None:
            for k in self.sign_file_list:
                result['signFileList'].append(k.to_map() if k else None)
        if self.staff_id is not None:
            result['staffId'] = self.staff_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractBizId') is not None:
            self.contract_biz_id = m.get('contractBizId')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('extInfo') is not None:
            self.ext_info = m.get('extInfo')
        if m.get('sealType') is not None:
            self.seal_type = m.get('sealType')
        if m.get('signDate') is not None:
            self.sign_date = m.get('signDate')
        self.sign_file_list = []
        if m.get('signFileList') is not None:
            for k in m.get('signFileList'):
                temp_model = SyncSignEventRequestSignFileList()
                self.sign_file_list.append(temp_model.from_map(k))
        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')
        return self


class SyncSignEventShrinkRequest(TeaModel):
    def __init__(
        self,
        contract_biz_id: str = None,
        corp_id: str = None,
        ext_info_shrink: str = None,
        seal_type_shrink: str = None,
        sign_date: int = None,
        sign_file_list_shrink: str = None,
        staff_id: str = None,
    ):
        self.contract_biz_id = contract_biz_id
        self.corp_id = corp_id
        self.ext_info_shrink = ext_info_shrink
        self.seal_type_shrink = seal_type_shrink
        self.sign_date = sign_date
        self.sign_file_list_shrink = sign_file_list_shrink
        self.staff_id = staff_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_biz_id is not None:
            result['contractBizId'] = self.contract_biz_id
        if self.corp_id is not None:
            result['corpId'] = self.corp_id
        if self.ext_info_shrink is not None:
            result['extInfo'] = self.ext_info_shrink
        if self.seal_type_shrink is not None:
            result['sealType'] = self.seal_type_shrink
        if self.sign_date is not None:
            result['signDate'] = self.sign_date
        if self.sign_file_list_shrink is not None:
            result['signFileList'] = self.sign_file_list_shrink
        if self.staff_id is not None:
            result['staffId'] = self.staff_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contractBizId') is not None:
            self.contract_biz_id = m.get('contractBizId')
        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')
        if m.get('extInfo') is not None:
            self.ext_info_shrink = m.get('extInfo')
        if m.get('sealType') is not None:
            self.seal_type_shrink = m.get('sealType')
        if m.get('signDate') is not None:
            self.sign_date = m.get('signDate')
        if m.get('signFileList') is not None:
            self.sign_file_list_shrink = m.get('signFileList')
        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')
        return self


class SyncSignEventResponseBodyResult(TeaModel):
    def __init__(
        self,
        result: bool = None,
    ):
        self.result = result

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            self.result = m.get('result')
        return self


class SyncSignEventResponseBody(TeaModel):
    def __init__(
        self,
        result: SyncSignEventResponseBodyResult = None,
        success: bool = None,
    ):
        self.result = result
        self.success = success

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = SyncSignEventResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class SyncSignEventResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: SyncSignEventResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = SyncSignEventResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UpdateChecklistRuleHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class UpdateChecklistRuleRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        description: str = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.corp_id = corp_id
        self.description = description
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corp_id'] = self.corp_id
        if self.description is not None:
            result['description'] = self.description
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corp_id') is not None:
            self.corp_id = m.get('corp_id')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class UpdateChecklistRuleResponseBodyDataRuleItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class UpdateChecklistRuleResponseBodyDataRule(TeaModel):
    def __init__(
        self,
        custom: bool = None,
        description: str = None,
        id: str = None,
        items: List[UpdateChecklistRuleResponseBodyDataRuleItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.custom = custom
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.custom is not None:
            result['custom'] = self.custom
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = UpdateChecklistRuleResponseBodyDataRuleItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class UpdateChecklistRuleResponseBodyData(TeaModel):
    def __init__(
        self,
        rule: UpdateChecklistRuleResponseBodyDataRule = None,
    ):
        self.rule = rule

    def validate(self):
        if self.rule:
            self.rule.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.rule is not None:
            result['rule'] = self.rule.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('rule') is not None:
            temp_model = UpdateChecklistRuleResponseBodyDataRule()
            self.rule = temp_model.from_map(m['rule'])
        return self


class UpdateChecklistRuleResponseBody(TeaModel):
    def __init__(
        self,
        data: UpdateChecklistRuleResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = UpdateChecklistRuleResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class UpdateChecklistRuleResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UpdateChecklistRuleResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = UpdateChecklistRuleResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UpdateReviewChecklistHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class UpdateReviewChecklistRequestRulesItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class UpdateReviewChecklistRequestRules(TeaModel):
    def __init__(
        self,
        custom: bool = None,
        description: str = None,
        id: str = None,
        items: List[UpdateReviewChecklistRequestRulesItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.custom = custom
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.custom is not None:
            result['custom'] = self.custom
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = UpdateReviewChecklistRequestRulesItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class UpdateReviewChecklistRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        name: str = None,
        rules: List[UpdateReviewChecklistRequestRules] = None,
    ):
        self.corp_id = corp_id
        self.name = name
        self.rules = rules

    def validate(self):
        if self.rules:
            for k in self.rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corp_id'] = self.corp_id
        if self.name is not None:
            result['name'] = self.name
        result['rules'] = []
        if self.rules is not None:
            for k in self.rules:
                result['rules'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corp_id') is not None:
            self.corp_id = m.get('corp_id')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.rules = []
        if m.get('rules') is not None:
            for k in m.get('rules'):
                temp_model = UpdateReviewChecklistRequestRules()
                self.rules.append(temp_model.from_map(k))
        return self


class UpdateReviewChecklistShrinkRequest(TeaModel):
    def __init__(
        self,
        corp_id: str = None,
        name: str = None,
        rules_shrink: str = None,
    ):
        self.corp_id = corp_id
        self.name = name
        self.rules_shrink = rules_shrink

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.corp_id is not None:
            result['corp_id'] = self.corp_id
        if self.name is not None:
            result['name'] = self.name
        if self.rules_shrink is not None:
            result['rules'] = self.rules_shrink
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('corp_id') is not None:
            self.corp_id = m.get('corp_id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('rules') is not None:
            self.rules_shrink = m.get('rules')
        return self


class UpdateReviewChecklistResponseBodyDataChecklistRulesItems(TeaModel):
    def __init__(
        self,
        criteria: str = None,
        enabled: bool = None,
        id: str = None,
        name: str = None,
        severity: str = None,
    ):
        self.criteria = criteria
        self.enabled = enabled
        self.id = id
        self.name = name
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.criteria is not None:
            result['criteria'] = self.criteria
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.severity is not None:
            result['severity'] = self.severity
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('criteria') is not None:
            self.criteria = m.get('criteria')
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('severity') is not None:
            self.severity = m.get('severity')
        return self


class UpdateReviewChecklistResponseBodyDataChecklistRules(TeaModel):
    def __init__(
        self,
        custom: bool = None,
        description: str = None,
        id: str = None,
        items: List[UpdateReviewChecklistResponseBodyDataChecklistRulesItems] = None,
        name: str = None,
        risk_level: str = None,
        standpoint: str = None,
    ):
        self.custom = custom
        self.description = description
        self.id = id
        self.items = items
        self.name = name
        self.risk_level = risk_level
        self.standpoint = standpoint

    def validate(self):
        if self.items:
            for k in self.items:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.custom is not None:
            result['custom'] = self.custom
        if self.description is not None:
            result['description'] = self.description
        if self.id is not None:
            result['id'] = self.id
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.risk_level is not None:
            result['risk_level'] = self.risk_level
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('custom') is not None:
            self.custom = m.get('custom')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('id') is not None:
            self.id = m.get('id')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = UpdateReviewChecklistResponseBodyDataChecklistRulesItems()
                self.items.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('risk_level') is not None:
            self.risk_level = m.get('risk_level')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class UpdateReviewChecklistResponseBodyDataChecklist(TeaModel):
    def __init__(
        self,
        created_at: str = None,
        id: str = None,
        name: str = None,
        rules: List[UpdateReviewChecklistResponseBodyDataChecklistRules] = None,
        updated_at: str = None,
        version: int = None,
    ):
        self.created_at = created_at
        self.id = id
        self.name = name
        self.rules = rules
        self.updated_at = updated_at
        self.version = version

    def validate(self):
        if self.rules:
            for k in self.rules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.created_at is not None:
            result['created_at'] = self.created_at
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        result['rules'] = []
        if self.rules is not None:
            for k in self.rules:
                result['rules'].append(k.to_map() if k else None)
        if self.updated_at is not None:
            result['updated_at'] = self.updated_at
        if self.version is not None:
            result['version'] = self.version
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('created_at') is not None:
            self.created_at = m.get('created_at')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.rules = []
        if m.get('rules') is not None:
            for k in m.get('rules'):
                temp_model = UpdateReviewChecklistResponseBodyDataChecklistRules()
                self.rules.append(temp_model.from_map(k))
        if m.get('updated_at') is not None:
            self.updated_at = m.get('updated_at')
        if m.get('version') is not None:
            self.version = m.get('version')
        return self


class UpdateReviewChecklistResponseBodyData(TeaModel):
    def __init__(
        self,
        checklist: UpdateReviewChecklistResponseBodyDataChecklist = None,
    ):
        self.checklist = checklist

    def validate(self):
        if self.checklist:
            self.checklist.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.checklist is not None:
            result['checklist'] = self.checklist.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('checklist') is not None:
            temp_model = UpdateReviewChecklistResponseBodyDataChecklist()
            self.checklist = temp_model.from_map(m['checklist'])
        return self


class UpdateReviewChecklistResponseBody(TeaModel):
    def __init__(
        self,
        data: UpdateReviewChecklistResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = UpdateReviewChecklistResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class UpdateReviewChecklistResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UpdateReviewChecklistResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = UpdateReviewChecklistResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UploadContractReviewByUrlHeaders(TeaModel):
    def __init__(
        self,
        common_headers: Dict[str, str] = None,
        x_acs_dingtalk_access_token: str = None,
    ):
        self.common_headers = common_headers
        self.x_acs_dingtalk_access_token = x_acs_dingtalk_access_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.common_headers is not None:
            result['commonHeaders'] = self.common_headers
        if self.x_acs_dingtalk_access_token is not None:
            result['x-acs-dingtalk-access-token'] = self.x_acs_dingtalk_access_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('commonHeaders') is not None:
            self.common_headers = m.get('commonHeaders')
        if m.get('x-acs-dingtalk-access-token') is not None:
            self.x_acs_dingtalk_access_token = m.get('x-acs-dingtalk-access-token')
        return self


class UploadContractReviewByUrlRequest(TeaModel):
    def __init__(
        self,
        file_url: str = None,
        filename: str = None,
        session_id: str = None,
    ):
        self.file_url = file_url
        self.filename = filename
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.file_url is not None:
            result['file_url'] = self.file_url
        if self.filename is not None:
            result['filename'] = self.filename
        if self.session_id is not None:
            result['session_id'] = self.session_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('file_url') is not None:
            self.file_url = m.get('file_url')
        if m.get('filename') is not None:
            self.filename = m.get('filename')
        if m.get('session_id') is not None:
            self.session_id = m.get('session_id')
        return self


class UploadContractReviewByUrlResponseBodyDataRecommended(TeaModel):
    def __init__(
        self,
        contract_type: str = None,
        scale: str = None,
        standpoint: str = None,
    ):
        self.contract_type = contract_type
        self.scale = scale
        self.standpoint = standpoint

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.contract_type is not None:
            result['contract_type'] = self.contract_type
        if self.scale is not None:
            result['scale'] = self.scale
        if self.standpoint is not None:
            result['standpoint'] = self.standpoint
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('contract_type') is not None:
            self.contract_type = m.get('contract_type')
        if m.get('scale') is not None:
            self.scale = m.get('scale')
        if m.get('standpoint') is not None:
            self.standpoint = m.get('standpoint')
        return self


class UploadContractReviewByUrlResponseBodyDataWeboffice(TeaModel):
    def __init__(
        self,
        url: str = None,
    ):
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class UploadContractReviewByUrlResponseBodyData(TeaModel):
    def __init__(
        self,
        overview_summary: str = None,
        recommendation_fallback: bool = None,
        recommended: UploadContractReviewByUrlResponseBodyDataRecommended = None,
        review_id: str = None,
        weboffice: UploadContractReviewByUrlResponseBodyDataWeboffice = None,
    ):
        self.overview_summary = overview_summary
        self.recommendation_fallback = recommendation_fallback
        self.recommended = recommended
        self.review_id = review_id
        self.weboffice = weboffice

    def validate(self):
        if self.recommended:
            self.recommended.validate()
        if self.weboffice:
            self.weboffice.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.overview_summary is not None:
            result['overview_summary'] = self.overview_summary
        if self.recommendation_fallback is not None:
            result['recommendation_fallback'] = self.recommendation_fallback
        if self.recommended is not None:
            result['recommended'] = self.recommended.to_map()
        if self.review_id is not None:
            result['review_id'] = self.review_id
        if self.weboffice is not None:
            result['weboffice'] = self.weboffice.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('overview_summary') is not None:
            self.overview_summary = m.get('overview_summary')
        if m.get('recommendation_fallback') is not None:
            self.recommendation_fallback = m.get('recommendation_fallback')
        if m.get('recommended') is not None:
            temp_model = UploadContractReviewByUrlResponseBodyDataRecommended()
            self.recommended = temp_model.from_map(m['recommended'])
        if m.get('review_id') is not None:
            self.review_id = m.get('review_id')
        if m.get('weboffice') is not None:
            temp_model = UploadContractReviewByUrlResponseBodyDataWeboffice()
            self.weboffice = temp_model.from_map(m['weboffice'])
        return self


class UploadContractReviewByUrlResponseBody(TeaModel):
    def __init__(
        self,
        data: UploadContractReviewByUrlResponseBodyData = None,
    ):
        self.data = data

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.data is not None:
            result['data'] = self.data.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = UploadContractReviewByUrlResponseBodyData()
            self.data = temp_model.from_map(m['data'])
        return self


class UploadContractReviewByUrlResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UploadContractReviewByUrlResponseBody = None,
    ):
        self.headers = headers
        self.status_code = status_code
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.headers is not None:
            result['headers'] = self.headers
        if self.status_code is not None:
            result['statusCode'] = self.status_code
        if self.body is not None:
            result['body'] = self.body.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('headers') is not None:
            self.headers = m.get('headers')
        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')
        if m.get('body') is not None:
            temp_model = UploadContractReviewByUrlResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


