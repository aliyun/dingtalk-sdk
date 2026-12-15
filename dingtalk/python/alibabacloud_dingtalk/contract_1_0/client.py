# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from Tea.core import TeaCore
from typing import Dict

from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi import models as open_api_models
from alibabacloud_gateway_dingtalk.client import Client as GatewayClientClient
from alibabacloud_tea_util.client import Client as UtilClient
from alibabacloud_dingtalk.contract_1_0 import models as dingtalkcontract__1__0_models
from alibabacloud_tea_util import models as util_models
from alibabacloud_openapi_util.client import Client as OpenApiUtilClient


class Client(OpenApiClient):
    """
    *\
    """
    def __init__(
        self, 
        config: open_api_models.Config,
    ):
        super().__init__(config)
        self._product_id = 'dingtalk'
        gateway_client = GatewayClientClient()
        self._spi = gateway_client
        self._endpoint_rule = ''
        if UtilClient.empty(self._endpoint):
            self._endpoint = 'api.dingtalk.com'

    def analyze_subject_transaction_risk_with_options(
        self,
        request: dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskRequest,
        headers: dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskResponse:
        """
        @summary 相对方交易风险分析
        
        @param request: AnalyzeSubjectTransactionRiskRequest
        @param headers: AnalyzeSubjectTransactionRiskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: AnalyzeSubjectTransactionRiskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.contract_id):
            query['contractId'] = request.contract_id
        if not UtilClient.is_unset(request.corp_id):
            query['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.history_end_time):
            query['historyEndTime'] = request.history_end_time
        if not UtilClient.is_unset(request.history_start_time):
            query['historyStartTime'] = request.history_start_time
        if not UtilClient.is_unset(request.staff_id):
            query['staffId'] = request.staff_id
        if not UtilClient.is_unset(request.subject_unique_code):
            query['subjectUniqueCode'] = request.subject_unique_code
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='AnalyzeSubjectTransactionRisk',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/subjects/transaction-risks/analyze',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskResponse(),
            self.execute(params, req, runtime)
        )

    async def analyze_subject_transaction_risk_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskRequest,
        headers: dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskResponse:
        """
        @summary 相对方交易风险分析
        
        @param request: AnalyzeSubjectTransactionRiskRequest
        @param headers: AnalyzeSubjectTransactionRiskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: AnalyzeSubjectTransactionRiskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.contract_id):
            query['contractId'] = request.contract_id
        if not UtilClient.is_unset(request.corp_id):
            query['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.history_end_time):
            query['historyEndTime'] = request.history_end_time
        if not UtilClient.is_unset(request.history_start_time):
            query['historyStartTime'] = request.history_start_time
        if not UtilClient.is_unset(request.staff_id):
            query['staffId'] = request.staff_id
        if not UtilClient.is_unset(request.subject_unique_code):
            query['subjectUniqueCode'] = request.subject_unique_code
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='AnalyzeSubjectTransactionRisk',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/subjects/transaction-risks/analyze',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def analyze_subject_transaction_risk(
        self,
        request: dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskRequest,
    ) -> dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskResponse:
        """
        @summary 相对方交易风险分析
        
        @param request: AnalyzeSubjectTransactionRiskRequest
        @return: AnalyzeSubjectTransactionRiskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskHeaders()
        return self.analyze_subject_transaction_risk_with_options(request, headers, runtime)

    async def analyze_subject_transaction_risk_async(
        self,
        request: dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskRequest,
    ) -> dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskResponse:
        """
        @summary 相对方交易风险分析
        
        @param request: AnalyzeSubjectTransactionRiskRequest
        @return: AnalyzeSubjectTransactionRiskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.AnalyzeSubjectTransactionRiskHeaders()
        return await self.analyze_subject_transaction_risk_with_options_async(request, headers, runtime)

    def async_create_contract_analysis_with_options(
        self,
        request: dingtalkcontract__1__0_models.AsyncCreateContractAnalysisRequest,
        headers: dingtalkcontract__1__0_models.AsyncCreateContractAnalysisHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.AsyncCreateContractAnalysisResponse:
        """
        @summary 异步发起合同解析
        
        @param request: AsyncCreateContractAnalysisRequest
        @param headers: AsyncCreateContractAnalysisHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: AsyncCreateContractAnalysisResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_info):
            body['fileInfo'] = request.file_info
        if not UtilClient.is_unset(request.originator_user_id):
            body['originatorUserId'] = request.originator_user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='AsyncCreateContractAnalysis',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/asyncCreateContractAnalysis',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.AsyncCreateContractAnalysisResponse(),
            self.execute(params, req, runtime)
        )

    async def async_create_contract_analysis_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.AsyncCreateContractAnalysisRequest,
        headers: dingtalkcontract__1__0_models.AsyncCreateContractAnalysisHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.AsyncCreateContractAnalysisResponse:
        """
        @summary 异步发起合同解析
        
        @param request: AsyncCreateContractAnalysisRequest
        @param headers: AsyncCreateContractAnalysisHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: AsyncCreateContractAnalysisResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_info):
            body['fileInfo'] = request.file_info
        if not UtilClient.is_unset(request.originator_user_id):
            body['originatorUserId'] = request.originator_user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='AsyncCreateContractAnalysis',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/asyncCreateContractAnalysis',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.AsyncCreateContractAnalysisResponse(),
            await self.execute_async(params, req, runtime)
        )

    def async_create_contract_analysis(
        self,
        request: dingtalkcontract__1__0_models.AsyncCreateContractAnalysisRequest,
    ) -> dingtalkcontract__1__0_models.AsyncCreateContractAnalysisResponse:
        """
        @summary 异步发起合同解析
        
        @param request: AsyncCreateContractAnalysisRequest
        @return: AsyncCreateContractAnalysisResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.AsyncCreateContractAnalysisHeaders()
        return self.async_create_contract_analysis_with_options(request, headers, runtime)

    async def async_create_contract_analysis_async(
        self,
        request: dingtalkcontract__1__0_models.AsyncCreateContractAnalysisRequest,
    ) -> dingtalkcontract__1__0_models.AsyncCreateContractAnalysisResponse:
        """
        @summary 异步发起合同解析
        
        @param request: AsyncCreateContractAnalysisRequest
        @return: AsyncCreateContractAnalysisResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.AsyncCreateContractAnalysisHeaders()
        return await self.async_create_contract_analysis_with_options_async(request, headers, runtime)

    def cancel_contract_review_with_options(
        self,
        request: dingtalkcontract__1__0_models.CancelContractReviewRequest,
        headers: dingtalkcontract__1__0_models.CancelContractReviewHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CancelContractReviewResponse:
        """
        @summary 智能法务取消合同审查
        
        @param request: CancelContractReviewRequest
        @param headers: CancelContractReviewHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CancelContractReviewResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.review_type):
            body['reviewType'] = request.review_type
        if not UtilClient.is_unset(request.task_id):
            body['taskId'] = request.task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CancelContractReview',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/cancel',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CancelContractReviewResponse(),
            self.execute(params, req, runtime)
        )

    async def cancel_contract_review_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CancelContractReviewRequest,
        headers: dingtalkcontract__1__0_models.CancelContractReviewHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CancelContractReviewResponse:
        """
        @summary 智能法务取消合同审查
        
        @param request: CancelContractReviewRequest
        @param headers: CancelContractReviewHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CancelContractReviewResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.review_type):
            body['reviewType'] = request.review_type
        if not UtilClient.is_unset(request.task_id):
            body['taskId'] = request.task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CancelContractReview',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/cancel',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CancelContractReviewResponse(),
            await self.execute_async(params, req, runtime)
        )

    def cancel_contract_review(
        self,
        request: dingtalkcontract__1__0_models.CancelContractReviewRequest,
    ) -> dingtalkcontract__1__0_models.CancelContractReviewResponse:
        """
        @summary 智能法务取消合同审查
        
        @param request: CancelContractReviewRequest
        @return: CancelContractReviewResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CancelContractReviewHeaders()
        return self.cancel_contract_review_with_options(request, headers, runtime)

    async def cancel_contract_review_async(
        self,
        request: dingtalkcontract__1__0_models.CancelContractReviewRequest,
    ) -> dingtalkcontract__1__0_models.CancelContractReviewResponse:
        """
        @summary 智能法务取消合同审查
        
        @param request: CancelContractReviewRequest
        @return: CancelContractReviewResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CancelContractReviewHeaders()
        return await self.cancel_contract_review_with_options_async(request, headers, runtime)

    def cancel_review_order_with_options(
        self,
        request: dingtalkcontract__1__0_models.CancelReviewOrderRequest,
        headers: dingtalkcontract__1__0_models.CancelReviewOrderHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CancelReviewOrderResponse:
        """
        @summary 取消审查工单接口
        
        @param request: CancelReviewOrderRequest
        @param headers: CancelReviewOrderHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CancelReviewOrderResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.end_files):
            body['endFiles'] = request.end_files
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.order_id):
            body['orderId'] = request.order_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CancelReviewOrder',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/reviews/cancel',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CancelReviewOrderResponse(),
            self.execute(params, req, runtime)
        )

    async def cancel_review_order_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CancelReviewOrderRequest,
        headers: dingtalkcontract__1__0_models.CancelReviewOrderHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CancelReviewOrderResponse:
        """
        @summary 取消审查工单接口
        
        @param request: CancelReviewOrderRequest
        @param headers: CancelReviewOrderHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CancelReviewOrderResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.end_files):
            body['endFiles'] = request.end_files
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.order_id):
            body['orderId'] = request.order_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CancelReviewOrder',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/reviews/cancel',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CancelReviewOrderResponse(),
            await self.execute_async(params, req, runtime)
        )

    def cancel_review_order(
        self,
        request: dingtalkcontract__1__0_models.CancelReviewOrderRequest,
    ) -> dingtalkcontract__1__0_models.CancelReviewOrderResponse:
        """
        @summary 取消审查工单接口
        
        @param request: CancelReviewOrderRequest
        @return: CancelReviewOrderResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CancelReviewOrderHeaders()
        return self.cancel_review_order_with_options(request, headers, runtime)

    async def cancel_review_order_async(
        self,
        request: dingtalkcontract__1__0_models.CancelReviewOrderRequest,
    ) -> dingtalkcontract__1__0_models.CancelReviewOrderResponse:
        """
        @summary 取消审查工单接口
        
        @param request: CancelReviewOrderRequest
        @return: CancelReviewOrderResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CancelReviewOrderHeaders()
        return await self.cancel_review_order_with_options_async(request, headers, runtime)

    def check_esign_file_with_options(
        self,
        request: dingtalkcontract__1__0_models.CheckEsignFileRequest,
        headers: dingtalkcontract__1__0_models.CheckEsignFileHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CheckEsignFileResponse:
        """
        @summary 查询esign文件是否正常
        
        @param request: CheckEsignFileRequest
        @param headers: CheckEsignFileHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CheckEsignFileResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
        if not UtilClient.is_unset(request.space_id):
            body['spaceId'] = request.space_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CheckEsignFile',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esignFiles/check',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CheckEsignFileResponse(),
            self.execute(params, req, runtime)
        )

    async def check_esign_file_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CheckEsignFileRequest,
        headers: dingtalkcontract__1__0_models.CheckEsignFileHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CheckEsignFileResponse:
        """
        @summary 查询esign文件是否正常
        
        @param request: CheckEsignFileRequest
        @param headers: CheckEsignFileHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CheckEsignFileResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
        if not UtilClient.is_unset(request.space_id):
            body['spaceId'] = request.space_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CheckEsignFile',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esignFiles/check',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CheckEsignFileResponse(),
            await self.execute_async(params, req, runtime)
        )

    def check_esign_file(
        self,
        request: dingtalkcontract__1__0_models.CheckEsignFileRequest,
    ) -> dingtalkcontract__1__0_models.CheckEsignFileResponse:
        """
        @summary 查询esign文件是否正常
        
        @param request: CheckEsignFileRequest
        @return: CheckEsignFileResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CheckEsignFileHeaders()
        return self.check_esign_file_with_options(request, headers, runtime)

    async def check_esign_file_async(
        self,
        request: dingtalkcontract__1__0_models.CheckEsignFileRequest,
    ) -> dingtalkcontract__1__0_models.CheckEsignFileResponse:
        """
        @summary 查询esign文件是否正常
        
        @param request: CheckEsignFileRequest
        @return: CheckEsignFileResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CheckEsignFileHeaders()
        return await self.check_esign_file_with_options_async(request, headers, runtime)

    def confirm_contract_review_with_options(
        self,
        tmp_req: dingtalkcontract__1__0_models.ConfirmContractReviewRequest,
        headers: dingtalkcontract__1__0_models.ConfirmContractReviewHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.ConfirmContractReviewResponse:
        """
        @summary 确认发起合同审查
        
        @param tmp_req: ConfirmContractReviewRequest
        @param headers: ConfirmContractReviewHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ConfirmContractReviewResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.ConfirmContractReviewShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.custom_rules):
            request.custom_rules_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.custom_rules, 'custom_rules', 'json')
        body = {}
        if not UtilClient.is_unset(request.action):
            body['action'] = request.action
        if not UtilClient.is_unset(request.checklist_id):
            body['checklist_id'] = request.checklist_id
        if not UtilClient.is_unset(request.contract_type):
            body['contract_type'] = request.contract_type
        if not UtilClient.is_unset(request.custom_rules_shrink):
            body['custom_rules'] = request.custom_rules_shrink
        if not UtilClient.is_unset(request.review_id):
            body['review_id'] = request.review_id
        if not UtilClient.is_unset(request.scale):
            body['scale'] = request.scale
        if not UtilClient.is_unset(request.session_id):
            body['session_id'] = request.session_id
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='ConfirmContractReview',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review/confirm',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.ConfirmContractReviewResponse(),
            self.execute(params, req, runtime)
        )

    async def confirm_contract_review_with_options_async(
        self,
        tmp_req: dingtalkcontract__1__0_models.ConfirmContractReviewRequest,
        headers: dingtalkcontract__1__0_models.ConfirmContractReviewHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.ConfirmContractReviewResponse:
        """
        @summary 确认发起合同审查
        
        @param tmp_req: ConfirmContractReviewRequest
        @param headers: ConfirmContractReviewHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ConfirmContractReviewResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.ConfirmContractReviewShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.custom_rules):
            request.custom_rules_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.custom_rules, 'custom_rules', 'json')
        body = {}
        if not UtilClient.is_unset(request.action):
            body['action'] = request.action
        if not UtilClient.is_unset(request.checklist_id):
            body['checklist_id'] = request.checklist_id
        if not UtilClient.is_unset(request.contract_type):
            body['contract_type'] = request.contract_type
        if not UtilClient.is_unset(request.custom_rules_shrink):
            body['custom_rules'] = request.custom_rules_shrink
        if not UtilClient.is_unset(request.review_id):
            body['review_id'] = request.review_id
        if not UtilClient.is_unset(request.scale):
            body['scale'] = request.scale
        if not UtilClient.is_unset(request.session_id):
            body['session_id'] = request.session_id
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='ConfirmContractReview',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review/confirm',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.ConfirmContractReviewResponse(),
            await self.execute_async(params, req, runtime)
        )

    def confirm_contract_review(
        self,
        request: dingtalkcontract__1__0_models.ConfirmContractReviewRequest,
    ) -> dingtalkcontract__1__0_models.ConfirmContractReviewResponse:
        """
        @summary 确认发起合同审查
        
        @param request: ConfirmContractReviewRequest
        @return: ConfirmContractReviewResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.ConfirmContractReviewHeaders()
        return self.confirm_contract_review_with_options(request, headers, runtime)

    async def confirm_contract_review_async(
        self,
        request: dingtalkcontract__1__0_models.ConfirmContractReviewRequest,
    ) -> dingtalkcontract__1__0_models.ConfirmContractReviewResponse:
        """
        @summary 确认发起合同审查
        
        @param request: ConfirmContractReviewRequest
        @return: ConfirmContractReviewResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.ConfirmContractReviewHeaders()
        return await self.confirm_contract_review_with_options_async(request, headers, runtime)

    def contract_ai_review_result_notify_with_options(
        self,
        request: dingtalkcontract__1__0_models.ContractAiReviewResultNotifyRequest,
        headers: dingtalkcontract__1__0_models.ContractAiReviewResultNotifyHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.ContractAiReviewResultNotifyResponse:
        """
        @summary ai合同审查结果回调
        
        @param request: ContractAiReviewResultNotifyRequest
        @param headers: ContractAiReviewResultNotifyHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ContractAiReviewResultNotifyResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.annotations):
            body['annotations'] = request.annotations
        if not UtilClient.is_unset(request.contract_ai_review_corp_id):
            body['contractAiReviewCorpId'] = request.contract_ai_review_corp_id
        if not UtilClient.is_unset(request.contract_ai_review_id):
            body['contractAiReviewId'] = request.contract_ai_review_id
        if not UtilClient.is_unset(request.error_code):
            body['errorCode'] = request.error_code
        if not UtilClient.is_unset(request.error_msg):
            body['errorMsg'] = request.error_msg
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.success):
            body['success'] = request.success
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='ContractAiReviewResultNotify',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/aiReviews/results/notify',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.ContractAiReviewResultNotifyResponse(),
            self.execute(params, req, runtime)
        )

    async def contract_ai_review_result_notify_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.ContractAiReviewResultNotifyRequest,
        headers: dingtalkcontract__1__0_models.ContractAiReviewResultNotifyHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.ContractAiReviewResultNotifyResponse:
        """
        @summary ai合同审查结果回调
        
        @param request: ContractAiReviewResultNotifyRequest
        @param headers: ContractAiReviewResultNotifyHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ContractAiReviewResultNotifyResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.annotations):
            body['annotations'] = request.annotations
        if not UtilClient.is_unset(request.contract_ai_review_corp_id):
            body['contractAiReviewCorpId'] = request.contract_ai_review_corp_id
        if not UtilClient.is_unset(request.contract_ai_review_id):
            body['contractAiReviewId'] = request.contract_ai_review_id
        if not UtilClient.is_unset(request.error_code):
            body['errorCode'] = request.error_code
        if not UtilClient.is_unset(request.error_msg):
            body['errorMsg'] = request.error_msg
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.success):
            body['success'] = request.success
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='ContractAiReviewResultNotify',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/aiReviews/results/notify',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.ContractAiReviewResultNotifyResponse(),
            await self.execute_async(params, req, runtime)
        )

    def contract_ai_review_result_notify(
        self,
        request: dingtalkcontract__1__0_models.ContractAiReviewResultNotifyRequest,
    ) -> dingtalkcontract__1__0_models.ContractAiReviewResultNotifyResponse:
        """
        @summary ai合同审查结果回调
        
        @param request: ContractAiReviewResultNotifyRequest
        @return: ContractAiReviewResultNotifyResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.ContractAiReviewResultNotifyHeaders()
        return self.contract_ai_review_result_notify_with_options(request, headers, runtime)

    async def contract_ai_review_result_notify_async(
        self,
        request: dingtalkcontract__1__0_models.ContractAiReviewResultNotifyRequest,
    ) -> dingtalkcontract__1__0_models.ContractAiReviewResultNotifyResponse:
        """
        @summary ai合同审查结果回调
        
        @param request: ContractAiReviewResultNotifyRequest
        @return: ContractAiReviewResultNotifyResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.ContractAiReviewResultNotifyHeaders()
        return await self.contract_ai_review_result_notify_with_options_async(request, headers, runtime)

    def contract_benefit_consume_with_options(
        self,
        request: dingtalkcontract__1__0_models.ContractBenefitConsumeRequest,
        headers: dingtalkcontract__1__0_models.ContractBenefitConsumeHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.ContractBenefitConsumeResponse:
        """
        @summary 合同权益核销
        
        @param request: ContractBenefitConsumeRequest
        @param headers: ContractBenefitConsumeHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ContractBenefitConsumeResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.benefit_point):
            body['benefitPoint'] = request.benefit_point
        if not UtilClient.is_unset(request.biz_request_id):
            body['bizRequestId'] = request.biz_request_id
        if not UtilClient.is_unset(request.consume_quota):
            body['consumeQuota'] = request.consume_quota
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.ext_params):
            body['extParams'] = request.ext_params
        if not UtilClient.is_unset(request.isv_corp_id):
            body['isvCorpId'] = request.isv_corp_id
        if not UtilClient.is_unset(request.opt_union_id):
            body['optUnionId'] = request.opt_union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='ContractBenefitConsume',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/benefits/consume',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.ContractBenefitConsumeResponse(),
            self.execute(params, req, runtime)
        )

    async def contract_benefit_consume_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.ContractBenefitConsumeRequest,
        headers: dingtalkcontract__1__0_models.ContractBenefitConsumeHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.ContractBenefitConsumeResponse:
        """
        @summary 合同权益核销
        
        @param request: ContractBenefitConsumeRequest
        @param headers: ContractBenefitConsumeHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ContractBenefitConsumeResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.benefit_point):
            body['benefitPoint'] = request.benefit_point
        if not UtilClient.is_unset(request.biz_request_id):
            body['bizRequestId'] = request.biz_request_id
        if not UtilClient.is_unset(request.consume_quota):
            body['consumeQuota'] = request.consume_quota
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.ext_params):
            body['extParams'] = request.ext_params
        if not UtilClient.is_unset(request.isv_corp_id):
            body['isvCorpId'] = request.isv_corp_id
        if not UtilClient.is_unset(request.opt_union_id):
            body['optUnionId'] = request.opt_union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='ContractBenefitConsume',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/benefits/consume',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.ContractBenefitConsumeResponse(),
            await self.execute_async(params, req, runtime)
        )

    def contract_benefit_consume(
        self,
        request: dingtalkcontract__1__0_models.ContractBenefitConsumeRequest,
    ) -> dingtalkcontract__1__0_models.ContractBenefitConsumeResponse:
        """
        @summary 合同权益核销
        
        @param request: ContractBenefitConsumeRequest
        @return: ContractBenefitConsumeResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.ContractBenefitConsumeHeaders()
        return self.contract_benefit_consume_with_options(request, headers, runtime)

    async def contract_benefit_consume_async(
        self,
        request: dingtalkcontract__1__0_models.ContractBenefitConsumeRequest,
    ) -> dingtalkcontract__1__0_models.ContractBenefitConsumeResponse:
        """
        @summary 合同权益核销
        
        @param request: ContractBenefitConsumeRequest
        @return: ContractBenefitConsumeResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.ContractBenefitConsumeHeaders()
        return await self.contract_benefit_consume_with_options_async(request, headers, runtime)

    def create_checklist_rule_with_options(
        self,
        checklist_id: str,
        tmp_req: dingtalkcontract__1__0_models.CreateChecklistRuleRequest,
        headers: dingtalkcontract__1__0_models.CreateChecklistRuleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateChecklistRuleResponse:
        """
        @summary 在审查清单里创建自定义规则
        
        @param tmp_req: CreateChecklistRuleRequest
        @param headers: CreateChecklistRuleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateChecklistRuleResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.CreateChecklistRuleShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.items):
            request.items_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.items, 'items', 'json')
        body = {}
        if not UtilClient.is_unset(request.contract_type):
            body['contract_type'] = request.contract_type
        if not UtilClient.is_unset(request.corp_id):
            body['corp_id'] = request.corp_id
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.items_shrink):
            body['items'] = request.items_shrink
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.risk_level):
            body['risk_level'] = request.risk_level
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateChecklistRule',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}/rules',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateChecklistRuleResponse(),
            self.execute(params, req, runtime)
        )

    async def create_checklist_rule_with_options_async(
        self,
        checklist_id: str,
        tmp_req: dingtalkcontract__1__0_models.CreateChecklistRuleRequest,
        headers: dingtalkcontract__1__0_models.CreateChecklistRuleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateChecklistRuleResponse:
        """
        @summary 在审查清单里创建自定义规则
        
        @param tmp_req: CreateChecklistRuleRequest
        @param headers: CreateChecklistRuleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateChecklistRuleResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.CreateChecklistRuleShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.items):
            request.items_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.items, 'items', 'json')
        body = {}
        if not UtilClient.is_unset(request.contract_type):
            body['contract_type'] = request.contract_type
        if not UtilClient.is_unset(request.corp_id):
            body['corp_id'] = request.corp_id
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.items_shrink):
            body['items'] = request.items_shrink
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.risk_level):
            body['risk_level'] = request.risk_level
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateChecklistRule',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}/rules',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateChecklistRuleResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_checklist_rule(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.CreateChecklistRuleRequest,
    ) -> dingtalkcontract__1__0_models.CreateChecklistRuleResponse:
        """
        @summary 在审查清单里创建自定义规则
        
        @param request: CreateChecklistRuleRequest
        @return: CreateChecklistRuleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateChecklistRuleHeaders()
        return self.create_checklist_rule_with_options(checklist_id, request, headers, runtime)

    async def create_checklist_rule_async(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.CreateChecklistRuleRequest,
    ) -> dingtalkcontract__1__0_models.CreateChecklistRuleResponse:
        """
        @summary 在审查清单里创建自定义规则
        
        @param request: CreateChecklistRuleRequest
        @return: CreateChecklistRuleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateChecklistRuleHeaders()
        return await self.create_checklist_rule_with_options_async(checklist_id, request, headers, runtime)

    def create_contract_apps_compare_task_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsCompareTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractAppsCompareTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsCompareTaskResponse:
        """
        @summary 创建合同比对任务
        
        @param request: CreateContractAppsCompareTaskRequest
        @param headers: CreateContractAppsCompareTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractAppsCompareTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.comparative_file):
            body['comparativeFile'] = request.comparative_file
        if not UtilClient.is_unset(request.comparative_file_download_url):
            body['comparativeFileDownloadUrl'] = request.comparative_file_download_url
        if not UtilClient.is_unset(request.comparative_file_name):
            body['comparativeFileName'] = request.comparative_file_name
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.standard_file):
            body['standardFile'] = request.standard_file
        if not UtilClient.is_unset(request.standard_file_download_url):
            body['standardFileDownloadUrl'] = request.standard_file_download_url
        if not UtilClient.is_unset(request.standard_file_name):
            body['standardFileName'] = request.standard_file_name
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractAppsCompareTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/comparisonTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractAppsCompareTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_contract_apps_compare_task_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsCompareTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractAppsCompareTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsCompareTaskResponse:
        """
        @summary 创建合同比对任务
        
        @param request: CreateContractAppsCompareTaskRequest
        @param headers: CreateContractAppsCompareTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractAppsCompareTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.comparative_file):
            body['comparativeFile'] = request.comparative_file
        if not UtilClient.is_unset(request.comparative_file_download_url):
            body['comparativeFileDownloadUrl'] = request.comparative_file_download_url
        if not UtilClient.is_unset(request.comparative_file_name):
            body['comparativeFileName'] = request.comparative_file_name
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.standard_file):
            body['standardFile'] = request.standard_file
        if not UtilClient.is_unset(request.standard_file_download_url):
            body['standardFileDownloadUrl'] = request.standard_file_download_url
        if not UtilClient.is_unset(request.standard_file_name):
            body['standardFileName'] = request.standard_file_name
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractAppsCompareTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/comparisonTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractAppsCompareTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_contract_apps_compare_task(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsCompareTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsCompareTaskResponse:
        """
        @summary 创建合同比对任务
        
        @param request: CreateContractAppsCompareTaskRequest
        @return: CreateContractAppsCompareTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractAppsCompareTaskHeaders()
        return self.create_contract_apps_compare_task_with_options(request, headers, runtime)

    async def create_contract_apps_compare_task_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsCompareTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsCompareTaskResponse:
        """
        @summary 创建合同比对任务
        
        @param request: CreateContractAppsCompareTaskRequest
        @return: CreateContractAppsCompareTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractAppsCompareTaskHeaders()
        return await self.create_contract_apps_compare_task_with_options_async(request, headers, runtime)

    def create_contract_apps_extract_task_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsExtractTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractAppsExtractTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsExtractTaskResponse:
        """
        @summary 创建合同提取任务
        
        @param request: CreateContractAppsExtractTaskRequest
        @param headers: CreateContractAppsExtractTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractAppsExtractTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.extract_keys):
            body['extractKeys'] = request.extract_keys
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractAppsExtractTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/extractTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractAppsExtractTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_contract_apps_extract_task_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsExtractTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractAppsExtractTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsExtractTaskResponse:
        """
        @summary 创建合同提取任务
        
        @param request: CreateContractAppsExtractTaskRequest
        @param headers: CreateContractAppsExtractTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractAppsExtractTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.extract_keys):
            body['extractKeys'] = request.extract_keys
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractAppsExtractTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/extractTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractAppsExtractTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_contract_apps_extract_task(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsExtractTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsExtractTaskResponse:
        """
        @summary 创建合同提取任务
        
        @param request: CreateContractAppsExtractTaskRequest
        @return: CreateContractAppsExtractTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractAppsExtractTaskHeaders()
        return self.create_contract_apps_extract_task_with_options(request, headers, runtime)

    async def create_contract_apps_extract_task_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsExtractTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsExtractTaskResponse:
        """
        @summary 创建合同提取任务
        
        @param request: CreateContractAppsExtractTaskRequest
        @return: CreateContractAppsExtractTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractAppsExtractTaskHeaders()
        return await self.create_contract_apps_extract_task_with_options_async(request, headers, runtime)

    def create_contract_apps_review_task_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsReviewTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractAppsReviewTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsReviewTaskResponse:
        """
        @summary 创建合同审查任务
        
        @param request: CreateContractAppsReviewTaskRequest
        @param headers: CreateContractAppsReviewTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractAppsReviewTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.review_custom_rules):
            body['reviewCustomRules'] = request.review_custom_rules
        if not UtilClient.is_unset(request.rule_type):
            body['ruleType'] = request.rule_type
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractAppsReviewTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/reviewTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractAppsReviewTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_contract_apps_review_task_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsReviewTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractAppsReviewTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsReviewTaskResponse:
        """
        @summary 创建合同审查任务
        
        @param request: CreateContractAppsReviewTaskRequest
        @param headers: CreateContractAppsReviewTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractAppsReviewTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.review_custom_rules):
            body['reviewCustomRules'] = request.review_custom_rules
        if not UtilClient.is_unset(request.rule_type):
            body['ruleType'] = request.rule_type
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractAppsReviewTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/reviewTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractAppsReviewTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_contract_apps_review_task(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsReviewTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsReviewTaskResponse:
        """
        @summary 创建合同审查任务
        
        @param request: CreateContractAppsReviewTaskRequest
        @return: CreateContractAppsReviewTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractAppsReviewTaskHeaders()
        return self.create_contract_apps_review_task_with_options(request, headers, runtime)

    async def create_contract_apps_review_task_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsReviewTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsReviewTaskResponse:
        """
        @summary 创建合同审查任务
        
        @param request: CreateContractAppsReviewTaskRequest
        @return: CreateContractAppsReviewTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractAppsReviewTaskHeaders()
        return await self.create_contract_apps_review_task_with_options_async(request, headers, runtime)

    def create_contract_apps_terms_extract_eask_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskResponse:
        """
        @summary 创建合同条款抽取任务
        
        @param request: CreateContractAppsTermsExtractEaskRequest
        @param headers: CreateContractAppsTermsExtractEaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractAppsTermsExtractEaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.extract_rules):
            body['extractRules'] = request.extract_rules
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractAppsTermsExtractEask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/termsExtractTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_contract_apps_terms_extract_eask_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskResponse:
        """
        @summary 创建合同条款抽取任务
        
        @param request: CreateContractAppsTermsExtractEaskRequest
        @param headers: CreateContractAppsTermsExtractEaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractAppsTermsExtractEaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.extract_rules):
            body['extractRules'] = request.extract_rules
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractAppsTermsExtractEask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/termsExtractTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_contract_apps_terms_extract_eask(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskResponse:
        """
        @summary 创建合同条款抽取任务
        
        @param request: CreateContractAppsTermsExtractEaskRequest
        @return: CreateContractAppsTermsExtractEaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskHeaders()
        return self.create_contract_apps_terms_extract_eask_with_options(request, headers, runtime)

    async def create_contract_apps_terms_extract_eask_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskResponse:
        """
        @summary 创建合同条款抽取任务
        
        @param request: CreateContractAppsTermsExtractEaskRequest
        @return: CreateContractAppsTermsExtractEaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractAppsTermsExtractEaskHeaders()
        return await self.create_contract_apps_terms_extract_eask_with_options_async(request, headers, runtime)

    def create_contract_compare_task_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateContractCompareTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractCompareTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractCompareTaskResponse:
        """
        @summary 创建合同比对任务
        
        @param request: CreateContractCompareTaskRequest
        @param headers: CreateContractCompareTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractCompareTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.comparative_file):
            body['comparativeFile'] = request.comparative_file
        if not UtilClient.is_unset(request.comparative_file_download_url):
            body['comparativeFileDownloadUrl'] = request.comparative_file_download_url
        if not UtilClient.is_unset(request.comparative_file_name):
            body['comparativeFileName'] = request.comparative_file_name
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.standard_file):
            body['standardFile'] = request.standard_file
        if not UtilClient.is_unset(request.standard_file_download_url):
            body['standardFileDownloadUrl'] = request.standard_file_download_url
        if not UtilClient.is_unset(request.standard_file_name):
            body['standardFileName'] = request.standard_file_name
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractCompareTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/comparisonTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractCompareTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_contract_compare_task_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractCompareTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractCompareTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractCompareTaskResponse:
        """
        @summary 创建合同比对任务
        
        @param request: CreateContractCompareTaskRequest
        @param headers: CreateContractCompareTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractCompareTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.comparative_file):
            body['comparativeFile'] = request.comparative_file
        if not UtilClient.is_unset(request.comparative_file_download_url):
            body['comparativeFileDownloadUrl'] = request.comparative_file_download_url
        if not UtilClient.is_unset(request.comparative_file_name):
            body['comparativeFileName'] = request.comparative_file_name
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.standard_file):
            body['standardFile'] = request.standard_file
        if not UtilClient.is_unset(request.standard_file_download_url):
            body['standardFileDownloadUrl'] = request.standard_file_download_url
        if not UtilClient.is_unset(request.standard_file_name):
            body['standardFileName'] = request.standard_file_name
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractCompareTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/comparisonTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractCompareTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_contract_compare_task(
        self,
        request: dingtalkcontract__1__0_models.CreateContractCompareTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractCompareTaskResponse:
        """
        @summary 创建合同比对任务
        
        @param request: CreateContractCompareTaskRequest
        @return: CreateContractCompareTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractCompareTaskHeaders()
        return self.create_contract_compare_task_with_options(request, headers, runtime)

    async def create_contract_compare_task_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractCompareTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractCompareTaskResponse:
        """
        @summary 创建合同比对任务
        
        @param request: CreateContractCompareTaskRequest
        @return: CreateContractCompareTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractCompareTaskHeaders()
        return await self.create_contract_compare_task_with_options_async(request, headers, runtime)

    def create_contract_extract_task_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateContractExtractTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractExtractTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractExtractTaskResponse:
        """
        @summary 创建合同提取任务
        
        @param request: CreateContractExtractTaskRequest
        @param headers: CreateContractExtractTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractExtractTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.extract_keys):
            body['extractKeys'] = request.extract_keys
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractExtractTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/extractTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractExtractTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_contract_extract_task_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractExtractTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractExtractTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractExtractTaskResponse:
        """
        @summary 创建合同提取任务
        
        @param request: CreateContractExtractTaskRequest
        @param headers: CreateContractExtractTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractExtractTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.extract_keys):
            body['extractKeys'] = request.extract_keys
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractExtractTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/extractTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractExtractTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_contract_extract_task(
        self,
        request: dingtalkcontract__1__0_models.CreateContractExtractTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractExtractTaskResponse:
        """
        @summary 创建合同提取任务
        
        @param request: CreateContractExtractTaskRequest
        @return: CreateContractExtractTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractExtractTaskHeaders()
        return self.create_contract_extract_task_with_options(request, headers, runtime)

    async def create_contract_extract_task_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractExtractTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractExtractTaskResponse:
        """
        @summary 创建合同提取任务
        
        @param request: CreateContractExtractTaskRequest
        @return: CreateContractExtractTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractExtractTaskHeaders()
        return await self.create_contract_extract_task_with_options_async(request, headers, runtime)

    def create_contract_review_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateContractReviewRequest,
        headers: dingtalkcontract__1__0_models.CreateContractReviewHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractReviewResponse:
        """
        @summary 智能法务发起合同审查
        
        @param request: CreateContractReviewRequest
        @param headers: CreateContractReviewHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractReviewResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.company_list):
            body['companyList'] = request.company_list
        if not UtilClient.is_unset(request.custom_review_rules):
            body['customReviewRules'] = request.custom_review_rules
        if not UtilClient.is_unset(request.file_info):
            body['fileInfo'] = request.file_info
        if not UtilClient.is_unset(request.originator_user_id):
            body['originatorUserId'] = request.originator_user_id
        if not UtilClient.is_unset(request.review_position):
            body['reviewPosition'] = request.review_position
        if not UtilClient.is_unset(request.review_result_type):
            body['reviewResultType'] = request.review_result_type
        if not UtilClient.is_unset(request.review_type):
            body['reviewType'] = request.review_type
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractReview',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/create',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractReviewResponse(),
            self.execute(params, req, runtime)
        )

    async def create_contract_review_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractReviewRequest,
        headers: dingtalkcontract__1__0_models.CreateContractReviewHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractReviewResponse:
        """
        @summary 智能法务发起合同审查
        
        @param request: CreateContractReviewRequest
        @param headers: CreateContractReviewHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractReviewResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.company_list):
            body['companyList'] = request.company_list
        if not UtilClient.is_unset(request.custom_review_rules):
            body['customReviewRules'] = request.custom_review_rules
        if not UtilClient.is_unset(request.file_info):
            body['fileInfo'] = request.file_info
        if not UtilClient.is_unset(request.originator_user_id):
            body['originatorUserId'] = request.originator_user_id
        if not UtilClient.is_unset(request.review_position):
            body['reviewPosition'] = request.review_position
        if not UtilClient.is_unset(request.review_result_type):
            body['reviewResultType'] = request.review_result_type
        if not UtilClient.is_unset(request.review_type):
            body['reviewType'] = request.review_type
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractReview',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/create',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractReviewResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_contract_review(
        self,
        request: dingtalkcontract__1__0_models.CreateContractReviewRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractReviewResponse:
        """
        @summary 智能法务发起合同审查
        
        @param request: CreateContractReviewRequest
        @return: CreateContractReviewResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractReviewHeaders()
        return self.create_contract_review_with_options(request, headers, runtime)

    async def create_contract_review_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractReviewRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractReviewResponse:
        """
        @summary 智能法务发起合同审查
        
        @param request: CreateContractReviewRequest
        @return: CreateContractReviewResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractReviewHeaders()
        return await self.create_contract_review_with_options_async(request, headers, runtime)

    def create_contract_review_task_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateContractReviewTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractReviewTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractReviewTaskResponse:
        """
        @summary 创建合同审查任务
        
        @param request: CreateContractReviewTaskRequest
        @param headers: CreateContractReviewTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractReviewTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.review_custom_rules):
            body['reviewCustomRules'] = request.review_custom_rules
        if not UtilClient.is_unset(request.rule_type):
            body['ruleType'] = request.rule_type
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractReviewTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/reviewTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractReviewTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_contract_review_task_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractReviewTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateContractReviewTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateContractReviewTaskResponse:
        """
        @summary 创建合同审查任务
        
        @param request: CreateContractReviewTaskRequest
        @param headers: CreateContractReviewTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateContractReviewTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.contract_file):
            body['contractFile'] = request.contract_file
        if not UtilClient.is_unset(request.contract_file_download_url):
            body['contractFileDownloadUrl'] = request.contract_file_download_url
        if not UtilClient.is_unset(request.contract_file_name):
            body['contractFileName'] = request.contract_file_name
        if not UtilClient.is_unset(request.file_source):
            body['fileSource'] = request.file_source
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.review_custom_rules):
            body['reviewCustomRules'] = request.review_custom_rules
        if not UtilClient.is_unset(request.rule_type):
            body['ruleType'] = request.rule_type
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateContractReviewTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/reviewTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateContractReviewTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_contract_review_task(
        self,
        request: dingtalkcontract__1__0_models.CreateContractReviewTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractReviewTaskResponse:
        """
        @summary 创建合同审查任务
        
        @param request: CreateContractReviewTaskRequest
        @return: CreateContractReviewTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractReviewTaskHeaders()
        return self.create_contract_review_task_with_options(request, headers, runtime)

    async def create_contract_review_task_async(
        self,
        request: dingtalkcontract__1__0_models.CreateContractReviewTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateContractReviewTaskResponse:
        """
        @summary 创建合同审查任务
        
        @param request: CreateContractReviewTaskRequest
        @return: CreateContractReviewTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateContractReviewTaskHeaders()
        return await self.create_contract_review_task_with_options_async(request, headers, runtime)

    def create_review_checklist_with_options(
        self,
        tmp_req: dingtalkcontract__1__0_models.CreateReviewChecklistRequest,
        headers: dingtalkcontract__1__0_models.CreateReviewChecklistHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateReviewChecklistResponse:
        """
        @summary 创建自定义审查清单
        
        @param tmp_req: CreateReviewChecklistRequest
        @param headers: CreateReviewChecklistHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateReviewChecklistResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.CreateReviewChecklistShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.rules):
            request.rules_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.rules, 'rules', 'json')
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corp_id'] = request.corp_id
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.rules_shrink):
            body['rules'] = request.rules_shrink
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateReviewChecklist',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateReviewChecklistResponse(),
            self.execute(params, req, runtime)
        )

    async def create_review_checklist_with_options_async(
        self,
        tmp_req: dingtalkcontract__1__0_models.CreateReviewChecklistRequest,
        headers: dingtalkcontract__1__0_models.CreateReviewChecklistHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateReviewChecklistResponse:
        """
        @summary 创建自定义审查清单
        
        @param tmp_req: CreateReviewChecklistRequest
        @param headers: CreateReviewChecklistHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateReviewChecklistResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.CreateReviewChecklistShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.rules):
            request.rules_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.rules, 'rules', 'json')
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corp_id'] = request.corp_id
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.rules_shrink):
            body['rules'] = request.rules_shrink
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateReviewChecklist',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateReviewChecklistResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_review_checklist(
        self,
        request: dingtalkcontract__1__0_models.CreateReviewChecklistRequest,
    ) -> dingtalkcontract__1__0_models.CreateReviewChecklistResponse:
        """
        @summary 创建自定义审查清单
        
        @param request: CreateReviewChecklistRequest
        @return: CreateReviewChecklistResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateReviewChecklistHeaders()
        return self.create_review_checklist_with_options(request, headers, runtime)

    async def create_review_checklist_async(
        self,
        request: dingtalkcontract__1__0_models.CreateReviewChecklistRequest,
    ) -> dingtalkcontract__1__0_models.CreateReviewChecklistResponse:
        """
        @summary 创建自定义审查清单
        
        @param request: CreateReviewChecklistRequest
        @return: CreateReviewChecklistResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateReviewChecklistHeaders()
        return await self.create_review_checklist_with_options_async(request, headers, runtime)

    def create_sign_flow_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateSignFlowRequest,
        headers: dingtalkcontract__1__0_models.CreateSignFlowHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateSignFlowResponse:
        """
        @summary 创建签署流程
        
        @param request: CreateSignFlowRequest
        @param headers: CreateSignFlowHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateSignFlowResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_docs):
            body['signDocs'] = request.sign_docs
        if not UtilClient.is_unset(request.sign_flow_config):
            body['signFlowConfig'] = request.sign_flow_config
        if not UtilClient.is_unset(request.sign_flow_initiator):
            body['signFlowInitiator'] = request.sign_flow_initiator
        if not UtilClient.is_unset(request.signers):
            body['signers'] = request.signers
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateSignFlow',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/signFlow',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateSignFlowResponse(),
            self.execute(params, req, runtime)
        )

    async def create_sign_flow_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateSignFlowRequest,
        headers: dingtalkcontract__1__0_models.CreateSignFlowHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateSignFlowResponse:
        """
        @summary 创建签署流程
        
        @param request: CreateSignFlowRequest
        @param headers: CreateSignFlowHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateSignFlowResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_docs):
            body['signDocs'] = request.sign_docs
        if not UtilClient.is_unset(request.sign_flow_config):
            body['signFlowConfig'] = request.sign_flow_config
        if not UtilClient.is_unset(request.sign_flow_initiator):
            body['signFlowInitiator'] = request.sign_flow_initiator
        if not UtilClient.is_unset(request.signers):
            body['signers'] = request.signers
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateSignFlow',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/signFlow',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateSignFlowResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_sign_flow(
        self,
        request: dingtalkcontract__1__0_models.CreateSignFlowRequest,
    ) -> dingtalkcontract__1__0_models.CreateSignFlowResponse:
        """
        @summary 创建签署流程
        
        @param request: CreateSignFlowRequest
        @return: CreateSignFlowResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateSignFlowHeaders()
        return self.create_sign_flow_with_options(request, headers, runtime)

    async def create_sign_flow_async(
        self,
        request: dingtalkcontract__1__0_models.CreateSignFlowRequest,
    ) -> dingtalkcontract__1__0_models.CreateSignFlowResponse:
        """
        @summary 创建签署流程
        
        @param request: CreateSignFlowRequest
        @return: CreateSignFlowResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateSignFlowHeaders()
        return await self.create_sign_flow_with_options_async(request, headers, runtime)

    def create_template_process_task_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateTemplateProcessTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateTemplateProcessTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateTemplateProcessTaskResponse:
        """
        @summary 模版合成文件任务创建接口
        
        @param request: CreateTemplateProcessTaskRequest
        @param headers: CreateTemplateProcessTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTemplateProcessTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.fill_data):
            body['fillData'] = request.fill_data
        if not UtilClient.is_unset(request.form_id):
            body['formId'] = request.form_id
        if not UtilClient.is_unset(request.mode):
            body['mode'] = request.mode
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateTemplateProcessTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/template/file/createTask',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateTemplateProcessTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_template_process_task_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateTemplateProcessTaskRequest,
        headers: dingtalkcontract__1__0_models.CreateTemplateProcessTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateTemplateProcessTaskResponse:
        """
        @summary 模版合成文件任务创建接口
        
        @param request: CreateTemplateProcessTaskRequest
        @param headers: CreateTemplateProcessTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTemplateProcessTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.fill_data):
            body['fillData'] = request.fill_data
        if not UtilClient.is_unset(request.form_id):
            body['formId'] = request.form_id
        if not UtilClient.is_unset(request.mode):
            body['mode'] = request.mode
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateTemplateProcessTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/template/file/createTask',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateTemplateProcessTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_template_process_task(
        self,
        request: dingtalkcontract__1__0_models.CreateTemplateProcessTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateTemplateProcessTaskResponse:
        """
        @summary 模版合成文件任务创建接口
        
        @param request: CreateTemplateProcessTaskRequest
        @return: CreateTemplateProcessTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateTemplateProcessTaskHeaders()
        return self.create_template_process_task_with_options(request, headers, runtime)

    async def create_template_process_task_async(
        self,
        request: dingtalkcontract__1__0_models.CreateTemplateProcessTaskRequest,
    ) -> dingtalkcontract__1__0_models.CreateTemplateProcessTaskResponse:
        """
        @summary 模版合成文件任务创建接口
        
        @param request: CreateTemplateProcessTaskRequest
        @return: CreateTemplateProcessTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateTemplateProcessTaskHeaders()
        return await self.create_template_process_task_with_options_async(request, headers, runtime)

    def create_template_sign_flow_with_options(
        self,
        request: dingtalkcontract__1__0_models.CreateTemplateSignFlowRequest,
        headers: dingtalkcontract__1__0_models.CreateTemplateSignFlowHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateTemplateSignFlowResponse:
        """
        @summary 通过模板发起电子签署流程
        
        @param request: CreateTemplateSignFlowRequest
        @param headers: CreateTemplateSignFlowHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTemplateSignFlowResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.filler_assignments):
            body['fillerAssignments'] = request.filler_assignments
        if not UtilClient.is_unset(request.prefill_data):
            body['prefillData'] = request.prefill_data
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_flow_config):
            body['signFlowConfig'] = request.sign_flow_config
        if not UtilClient.is_unset(request.sign_flow_initiator):
            body['signFlowInitiator'] = request.sign_flow_initiator
        if not UtilClient.is_unset(request.signer_assignments):
            body['signerAssignments'] = request.signer_assignments
        if not UtilClient.is_unset(request.template_id):
            body['templateId'] = request.template_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        if not UtilClient.is_unset(request.version_id):
            body['versionId'] = request.version_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateTemplateSignFlow',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/templateSignFlow',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateTemplateSignFlowResponse(),
            self.execute(params, req, runtime)
        )

    async def create_template_sign_flow_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.CreateTemplateSignFlowRequest,
        headers: dingtalkcontract__1__0_models.CreateTemplateSignFlowHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.CreateTemplateSignFlowResponse:
        """
        @summary 通过模板发起电子签署流程
        
        @param request: CreateTemplateSignFlowRequest
        @param headers: CreateTemplateSignFlowHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTemplateSignFlowResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.filler_assignments):
            body['fillerAssignments'] = request.filler_assignments
        if not UtilClient.is_unset(request.prefill_data):
            body['prefillData'] = request.prefill_data
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_flow_config):
            body['signFlowConfig'] = request.sign_flow_config
        if not UtilClient.is_unset(request.sign_flow_initiator):
            body['signFlowInitiator'] = request.sign_flow_initiator
        if not UtilClient.is_unset(request.signer_assignments):
            body['signerAssignments'] = request.signer_assignments
        if not UtilClient.is_unset(request.template_id):
            body['templateId'] = request.template_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        if not UtilClient.is_unset(request.version_id):
            body['versionId'] = request.version_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateTemplateSignFlow',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/templateSignFlow',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.CreateTemplateSignFlowResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_template_sign_flow(
        self,
        request: dingtalkcontract__1__0_models.CreateTemplateSignFlowRequest,
    ) -> dingtalkcontract__1__0_models.CreateTemplateSignFlowResponse:
        """
        @summary 通过模板发起电子签署流程
        
        @param request: CreateTemplateSignFlowRequest
        @return: CreateTemplateSignFlowResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateTemplateSignFlowHeaders()
        return self.create_template_sign_flow_with_options(request, headers, runtime)

    async def create_template_sign_flow_async(
        self,
        request: dingtalkcontract__1__0_models.CreateTemplateSignFlowRequest,
    ) -> dingtalkcontract__1__0_models.CreateTemplateSignFlowResponse:
        """
        @summary 通过模板发起电子签署流程
        
        @param request: CreateTemplateSignFlowRequest
        @return: CreateTemplateSignFlowResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.CreateTemplateSignFlowHeaders()
        return await self.create_template_sign_flow_with_options_async(request, headers, runtime)

    def delete_checklist_rule_with_options(
        self,
        rule_id: str,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.DeleteChecklistRuleRequest,
        headers: dingtalkcontract__1__0_models.DeleteChecklistRuleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.DeleteChecklistRuleResponse:
        """
        @summary 删除审查清单里的自定义规则
        
        @param request: DeleteChecklistRuleRequest
        @param headers: DeleteChecklistRuleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteChecklistRuleResponse
        """
        UtilClient.validate_model(request)
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers
        )
        params = open_api_models.Params(
            action='DeleteChecklistRule',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}/rules/{rule_id}',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.DeleteChecklistRuleResponse(),
            self.execute(params, req, runtime)
        )

    async def delete_checklist_rule_with_options_async(
        self,
        rule_id: str,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.DeleteChecklistRuleRequest,
        headers: dingtalkcontract__1__0_models.DeleteChecklistRuleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.DeleteChecklistRuleResponse:
        """
        @summary 删除审查清单里的自定义规则
        
        @param request: DeleteChecklistRuleRequest
        @param headers: DeleteChecklistRuleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteChecklistRuleResponse
        """
        UtilClient.validate_model(request)
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers
        )
        params = open_api_models.Params(
            action='DeleteChecklistRule',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}/rules/{rule_id}',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.DeleteChecklistRuleResponse(),
            await self.execute_async(params, req, runtime)
        )

    def delete_checklist_rule(
        self,
        rule_id: str,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.DeleteChecklistRuleRequest,
    ) -> dingtalkcontract__1__0_models.DeleteChecklistRuleResponse:
        """
        @summary 删除审查清单里的自定义规则
        
        @param request: DeleteChecklistRuleRequest
        @return: DeleteChecklistRuleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.DeleteChecklistRuleHeaders()
        return self.delete_checklist_rule_with_options(rule_id, checklist_id, request, headers, runtime)

    async def delete_checklist_rule_async(
        self,
        rule_id: str,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.DeleteChecklistRuleRequest,
    ) -> dingtalkcontract__1__0_models.DeleteChecklistRuleResponse:
        """
        @summary 删除审查清单里的自定义规则
        
        @param request: DeleteChecklistRuleRequest
        @return: DeleteChecklistRuleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.DeleteChecklistRuleHeaders()
        return await self.delete_checklist_rule_with_options_async(rule_id, checklist_id, request, headers, runtime)

    def delete_review_checklist_with_options(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.DeleteReviewChecklistRequest,
        headers: dingtalkcontract__1__0_models.DeleteReviewChecklistHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.DeleteReviewChecklistResponse:
        """
        @summary 删除自定义审查清单
        
        @param request: DeleteReviewChecklistRequest
        @param headers: DeleteReviewChecklistHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteReviewChecklistResponse
        """
        UtilClient.validate_model(request)
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers
        )
        params = open_api_models.Params(
            action='DeleteReviewChecklist',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.DeleteReviewChecklistResponse(),
            self.execute(params, req, runtime)
        )

    async def delete_review_checklist_with_options_async(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.DeleteReviewChecklistRequest,
        headers: dingtalkcontract__1__0_models.DeleteReviewChecklistHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.DeleteReviewChecklistResponse:
        """
        @summary 删除自定义审查清单
        
        @param request: DeleteReviewChecklistRequest
        @param headers: DeleteReviewChecklistHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteReviewChecklistResponse
        """
        UtilClient.validate_model(request)
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers
        )
        params = open_api_models.Params(
            action='DeleteReviewChecklist',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.DeleteReviewChecklistResponse(),
            await self.execute_async(params, req, runtime)
        )

    def delete_review_checklist(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.DeleteReviewChecklistRequest,
    ) -> dingtalkcontract__1__0_models.DeleteReviewChecklistResponse:
        """
        @summary 删除自定义审查清单
        
        @param request: DeleteReviewChecklistRequest
        @return: DeleteReviewChecklistResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.DeleteReviewChecklistHeaders()
        return self.delete_review_checklist_with_options(checklist_id, request, headers, runtime)

    async def delete_review_checklist_async(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.DeleteReviewChecklistRequest,
    ) -> dingtalkcontract__1__0_models.DeleteReviewChecklistResponse:
        """
        @summary 删除自定义审查清单
        
        @param request: DeleteReviewChecklistRequest
        @return: DeleteReviewChecklistResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.DeleteReviewChecklistHeaders()
        return await self.delete_review_checklist_with_options_async(checklist_id, request, headers, runtime)

    def esign_query_approval_info_with_options(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryApprovalInfoRequest,
        headers: dingtalkcontract__1__0_models.EsignQueryApprovalInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignQueryApprovalInfoResponse:
        """
        @summary 天谷侧查询审批单
        
        @param request: EsignQueryApprovalInfoRequest
        @param headers: EsignQueryApprovalInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignQueryApprovalInfoResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.esign_flow_id):
            body['esignFlowId'] = request.esign_flow_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignQueryApprovalInfo',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/approvalInfos/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignQueryApprovalInfoResponse(),
            self.execute(params, req, runtime)
        )

    async def esign_query_approval_info_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryApprovalInfoRequest,
        headers: dingtalkcontract__1__0_models.EsignQueryApprovalInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignQueryApprovalInfoResponse:
        """
        @summary 天谷侧查询审批单
        
        @param request: EsignQueryApprovalInfoRequest
        @param headers: EsignQueryApprovalInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignQueryApprovalInfoResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.esign_flow_id):
            body['esignFlowId'] = request.esign_flow_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignQueryApprovalInfo',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/approvalInfos/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignQueryApprovalInfoResponse(),
            await self.execute_async(params, req, runtime)
        )

    def esign_query_approval_info(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryApprovalInfoRequest,
    ) -> dingtalkcontract__1__0_models.EsignQueryApprovalInfoResponse:
        """
        @summary 天谷侧查询审批单
        
        @param request: EsignQueryApprovalInfoRequest
        @return: EsignQueryApprovalInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignQueryApprovalInfoHeaders()
        return self.esign_query_approval_info_with_options(request, headers, runtime)

    async def esign_query_approval_info_async(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryApprovalInfoRequest,
    ) -> dingtalkcontract__1__0_models.EsignQueryApprovalInfoResponse:
        """
        @summary 天谷侧查询审批单
        
        @param request: EsignQueryApprovalInfoRequest
        @return: EsignQueryApprovalInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignQueryApprovalInfoHeaders()
        return await self.esign_query_approval_info_with_options_async(request, headers, runtime)

    def esign_query_grant_info_with_options(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryGrantInfoRequest,
        headers: dingtalkcontract__1__0_models.EsignQueryGrantInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignQueryGrantInfoResponse:
        """
        @summary 天谷侧查询授权信息接口
        
        @param request: EsignQueryGrantInfoRequest
        @param headers: EsignQueryGrantInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignQueryGrantInfoResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignQueryGrantInfo',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/anthInfos/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignQueryGrantInfoResponse(),
            self.execute(params, req, runtime)
        )

    async def esign_query_grant_info_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryGrantInfoRequest,
        headers: dingtalkcontract__1__0_models.EsignQueryGrantInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignQueryGrantInfoResponse:
        """
        @summary 天谷侧查询授权信息接口
        
        @param request: EsignQueryGrantInfoRequest
        @param headers: EsignQueryGrantInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignQueryGrantInfoResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignQueryGrantInfo',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/anthInfos/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignQueryGrantInfoResponse(),
            await self.execute_async(params, req, runtime)
        )

    def esign_query_grant_info(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryGrantInfoRequest,
    ) -> dingtalkcontract__1__0_models.EsignQueryGrantInfoResponse:
        """
        @summary 天谷侧查询授权信息接口
        
        @param request: EsignQueryGrantInfoRequest
        @return: EsignQueryGrantInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignQueryGrantInfoHeaders()
        return self.esign_query_grant_info_with_options(request, headers, runtime)

    async def esign_query_grant_info_async(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryGrantInfoRequest,
    ) -> dingtalkcontract__1__0_models.EsignQueryGrantInfoResponse:
        """
        @summary 天谷侧查询授权信息接口
        
        @param request: EsignQueryGrantInfoRequest
        @return: EsignQueryGrantInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignQueryGrantInfoHeaders()
        return await self.esign_query_grant_info_with_options_async(request, headers, runtime)

    def esign_query_identity_by_ticket_with_options(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryIdentityByTicketRequest,
        headers: dingtalkcontract__1__0_models.EsignQueryIdentityByTicketHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignQueryIdentityByTicketResponse:
        """
        @summary 天谷侧查询获取免登信息
        
        @param request: EsignQueryIdentityByTicketRequest
        @param headers: EsignQueryIdentityByTicketHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignQueryIdentityByTicketResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.ticket):
            body['ticket'] = request.ticket
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignQueryIdentityByTicket',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/tickets/identities/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignQueryIdentityByTicketResponse(),
            self.execute(params, req, runtime)
        )

    async def esign_query_identity_by_ticket_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryIdentityByTicketRequest,
        headers: dingtalkcontract__1__0_models.EsignQueryIdentityByTicketHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignQueryIdentityByTicketResponse:
        """
        @summary 天谷侧查询获取免登信息
        
        @param request: EsignQueryIdentityByTicketRequest
        @param headers: EsignQueryIdentityByTicketHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignQueryIdentityByTicketResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.ticket):
            body['ticket'] = request.ticket
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignQueryIdentityByTicket',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/tickets/identities/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignQueryIdentityByTicketResponse(),
            await self.execute_async(params, req, runtime)
        )

    def esign_query_identity_by_ticket(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryIdentityByTicketRequest,
    ) -> dingtalkcontract__1__0_models.EsignQueryIdentityByTicketResponse:
        """
        @summary 天谷侧查询获取免登信息
        
        @param request: EsignQueryIdentityByTicketRequest
        @return: EsignQueryIdentityByTicketResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignQueryIdentityByTicketHeaders()
        return self.esign_query_identity_by_ticket_with_options(request, headers, runtime)

    async def esign_query_identity_by_ticket_async(
        self,
        request: dingtalkcontract__1__0_models.EsignQueryIdentityByTicketRequest,
    ) -> dingtalkcontract__1__0_models.EsignQueryIdentityByTicketResponse:
        """
        @summary 天谷侧查询获取免登信息
        
        @param request: EsignQueryIdentityByTicketRequest
        @return: EsignQueryIdentityByTicketResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignQueryIdentityByTicketHeaders()
        return await self.esign_query_identity_by_ticket_with_options_async(request, headers, runtime)

    def esign_sync_event_with_options(
        self,
        request: dingtalkcontract__1__0_models.EsignSyncEventRequest,
        headers: dingtalkcontract__1__0_models.EsignSyncEventHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignSyncEventResponse:
        """
        @summary e签宝电子签事件同步回传接口
        
        @param request: EsignSyncEventRequest
        @param headers: EsignSyncEventHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignSyncEventResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.action):
            body['action'] = request.action
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.esign_data):
            body['esignData'] = request.esign_data
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignSyncEvent',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/events/sync',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignSyncEventResponse(),
            self.execute(params, req, runtime)
        )

    async def esign_sync_event_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.EsignSyncEventRequest,
        headers: dingtalkcontract__1__0_models.EsignSyncEventHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignSyncEventResponse:
        """
        @summary e签宝电子签事件同步回传接口
        
        @param request: EsignSyncEventRequest
        @param headers: EsignSyncEventHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignSyncEventResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.action):
            body['action'] = request.action
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.esign_data):
            body['esignData'] = request.esign_data
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignSyncEvent',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/events/sync',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignSyncEventResponse(),
            await self.execute_async(params, req, runtime)
        )

    def esign_sync_event(
        self,
        request: dingtalkcontract__1__0_models.EsignSyncEventRequest,
    ) -> dingtalkcontract__1__0_models.EsignSyncEventResponse:
        """
        @summary e签宝电子签事件同步回传接口
        
        @param request: EsignSyncEventRequest
        @return: EsignSyncEventResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignSyncEventHeaders()
        return self.esign_sync_event_with_options(request, headers, runtime)

    async def esign_sync_event_async(
        self,
        request: dingtalkcontract__1__0_models.EsignSyncEventRequest,
    ) -> dingtalkcontract__1__0_models.EsignSyncEventResponse:
        """
        @summary e签宝电子签事件同步回传接口
        
        @param request: EsignSyncEventRequest
        @return: EsignSyncEventResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignSyncEventHeaders()
        return await self.esign_sync_event_with_options_async(request, headers, runtime)

    def esign_user_verify_with_options(
        self,
        request: dingtalkcontract__1__0_models.EsignUserVerifyRequest,
        headers: dingtalkcontract__1__0_models.EsignUserVerifyHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignUserVerifyResponse:
        """
        @summary 校验钉钉用户能否访问e签宝页面接口
        
        @param request: EsignUserVerifyRequest
        @param headers: EsignUserVerifyHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignUserVerifyResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignUserVerify',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/user/verify',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignUserVerifyResponse(),
            self.execute(params, req, runtime)
        )

    async def esign_user_verify_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.EsignUserVerifyRequest,
        headers: dingtalkcontract__1__0_models.EsignUserVerifyHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.EsignUserVerifyResponse:
        """
        @summary 校验钉钉用户能否访问e签宝页面接口
        
        @param request: EsignUserVerifyRequest
        @param headers: EsignUserVerifyHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: EsignUserVerifyResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='EsignUserVerify',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/esign/user/verify',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.EsignUserVerifyResponse(),
            await self.execute_async(params, req, runtime)
        )

    def esign_user_verify(
        self,
        request: dingtalkcontract__1__0_models.EsignUserVerifyRequest,
    ) -> dingtalkcontract__1__0_models.EsignUserVerifyResponse:
        """
        @summary 校验钉钉用户能否访问e签宝页面接口
        
        @param request: EsignUserVerifyRequest
        @return: EsignUserVerifyResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignUserVerifyHeaders()
        return self.esign_user_verify_with_options(request, headers, runtime)

    async def esign_user_verify_async(
        self,
        request: dingtalkcontract__1__0_models.EsignUserVerifyRequest,
    ) -> dingtalkcontract__1__0_models.EsignUserVerifyResponse:
        """
        @summary 校验钉钉用户能否访问e签宝页面接口
        
        @param request: EsignUserVerifyRequest
        @return: EsignUserVerifyResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.EsignUserVerifyHeaders()
        return await self.esign_user_verify_with_options_async(request, headers, runtime)

    def finish_review_order_with_options(
        self,
        request: dingtalkcontract__1__0_models.FinishReviewOrderRequest,
        headers: dingtalkcontract__1__0_models.FinishReviewOrderHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.FinishReviewOrderResponse:
        """
        @summary 完成工单审查接口
        
        @param request: FinishReviewOrderRequest
        @param headers: FinishReviewOrderHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: FinishReviewOrderResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.end_files):
            body['endFiles'] = request.end_files
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.order_id):
            body['orderId'] = request.order_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='FinishReviewOrder',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/reviews/finish',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.FinishReviewOrderResponse(),
            self.execute(params, req, runtime)
        )

    async def finish_review_order_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.FinishReviewOrderRequest,
        headers: dingtalkcontract__1__0_models.FinishReviewOrderHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.FinishReviewOrderResponse:
        """
        @summary 完成工单审查接口
        
        @param request: FinishReviewOrderRequest
        @param headers: FinishReviewOrderHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: FinishReviewOrderResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.end_files):
            body['endFiles'] = request.end_files
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.order_id):
            body['orderId'] = request.order_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='FinishReviewOrder',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/reviews/finish',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.FinishReviewOrderResponse(),
            await self.execute_async(params, req, runtime)
        )

    def finish_review_order(
        self,
        request: dingtalkcontract__1__0_models.FinishReviewOrderRequest,
    ) -> dingtalkcontract__1__0_models.FinishReviewOrderResponse:
        """
        @summary 完成工单审查接口
        
        @param request: FinishReviewOrderRequest
        @return: FinishReviewOrderResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.FinishReviewOrderHeaders()
        return self.finish_review_order_with_options(request, headers, runtime)

    async def finish_review_order_async(
        self,
        request: dingtalkcontract__1__0_models.FinishReviewOrderRequest,
    ) -> dingtalkcontract__1__0_models.FinishReviewOrderResponse:
        """
        @summary 完成工单审查接口
        
        @param request: FinishReviewOrderRequest
        @return: FinishReviewOrderResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.FinishReviewOrderHeaders()
        return await self.finish_review_order_with_options_async(request, headers, runtime)

    def get_async_create_contract_analysis_with_options(
        self,
        request: dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisRequest,
        headers: dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisResponse:
        """
        @summary 异步发起合同解析结果
        
        @param request: GetAsyncCreateContractAnalysisRequest
        @param headers: GetAsyncCreateContractAnalysisHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAsyncCreateContractAnalysisResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_info):
            body['fileInfo'] = request.file_info
        if not UtilClient.is_unset(request.originator_user_id):
            body['originatorUserId'] = request.originator_user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetAsyncCreateContractAnalysis',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getAsyncContractAnalysisResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisResponse(),
            self.execute(params, req, runtime)
        )

    async def get_async_create_contract_analysis_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisRequest,
        headers: dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisResponse:
        """
        @summary 异步发起合同解析结果
        
        @param request: GetAsyncCreateContractAnalysisRequest
        @param headers: GetAsyncCreateContractAnalysisHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAsyncCreateContractAnalysisResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_info):
            body['fileInfo'] = request.file_info
        if not UtilClient.is_unset(request.originator_user_id):
            body['originatorUserId'] = request.originator_user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetAsyncCreateContractAnalysis',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getAsyncContractAnalysisResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_async_create_contract_analysis(
        self,
        request: dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisRequest,
    ) -> dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisResponse:
        """
        @summary 异步发起合同解析结果
        
        @param request: GetAsyncCreateContractAnalysisRequest
        @return: GetAsyncCreateContractAnalysisResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisHeaders()
        return self.get_async_create_contract_analysis_with_options(request, headers, runtime)

    async def get_async_create_contract_analysis_async(
        self,
        request: dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisRequest,
    ) -> dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisResponse:
        """
        @summary 异步发起合同解析结果
        
        @param request: GetAsyncCreateContractAnalysisRequest
        @return: GetAsyncCreateContractAnalysisResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetAsyncCreateContractAnalysisHeaders()
        return await self.get_async_create_contract_analysis_with_options_async(request, headers, runtime)

    def get_contract_analysis_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.GetContractAnalysisResultRequest,
        headers: dingtalkcontract__1__0_models.GetContractAnalysisResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractAnalysisResultResponse:
        """
        @summary 获取合同解析结果
        
        @param request: GetContractAnalysisResultRequest
        @param headers: GetContractAnalysisResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractAnalysisResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_info):
            body['fileInfo'] = request.file_info
        if not UtilClient.is_unset(request.originator_user_id):
            body['originatorUserId'] = request.originator_user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetContractAnalysisResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getContractAnalysisResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractAnalysisResultResponse(),
            self.execute(params, req, runtime)
        )

    async def get_contract_analysis_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractAnalysisResultRequest,
        headers: dingtalkcontract__1__0_models.GetContractAnalysisResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractAnalysisResultResponse:
        """
        @summary 获取合同解析结果
        
        @param request: GetContractAnalysisResultRequest
        @param headers: GetContractAnalysisResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractAnalysisResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_info):
            body['fileInfo'] = request.file_info
        if not UtilClient.is_unset(request.originator_user_id):
            body['originatorUserId'] = request.originator_user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetContractAnalysisResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getContractAnalysisResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractAnalysisResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_contract_analysis_result(
        self,
        request: dingtalkcontract__1__0_models.GetContractAnalysisResultRequest,
    ) -> dingtalkcontract__1__0_models.GetContractAnalysisResultResponse:
        """
        @summary 获取合同解析结果
        
        @param request: GetContractAnalysisResultRequest
        @return: GetContractAnalysisResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractAnalysisResultHeaders()
        return self.get_contract_analysis_result_with_options(request, headers, runtime)

    async def get_contract_analysis_result_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractAnalysisResultRequest,
    ) -> dingtalkcontract__1__0_models.GetContractAnalysisResultResponse:
        """
        @summary 获取合同解析结果
        
        @param request: GetContractAnalysisResultRequest
        @return: GetContractAnalysisResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractAnalysisResultHeaders()
        return await self.get_contract_analysis_result_with_options_async(request, headers, runtime)

    def get_contract_review_benefit_with_options(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewBenefitRequest,
        headers: dingtalkcontract__1__0_models.GetContractReviewBenefitHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractReviewBenefitResponse:
        """
        @summary 智能法务查询合同审查权益
        
        @param request: GetContractReviewBenefitRequest
        @param headers: GetContractReviewBenefitHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractReviewBenefitResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.review_type):
            body['reviewType'] = request.review_type
        if not UtilClient.is_unset(request.task_id):
            body['taskId'] = request.task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetContractReviewBenefit',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getBenefit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractReviewBenefitResponse(),
            self.execute(params, req, runtime)
        )

    async def get_contract_review_benefit_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewBenefitRequest,
        headers: dingtalkcontract__1__0_models.GetContractReviewBenefitHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractReviewBenefitResponse:
        """
        @summary 智能法务查询合同审查权益
        
        @param request: GetContractReviewBenefitRequest
        @param headers: GetContractReviewBenefitHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractReviewBenefitResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.review_type):
            body['reviewType'] = request.review_type
        if not UtilClient.is_unset(request.task_id):
            body['taskId'] = request.task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetContractReviewBenefit',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getBenefit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractReviewBenefitResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_contract_review_benefit(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewBenefitRequest,
    ) -> dingtalkcontract__1__0_models.GetContractReviewBenefitResponse:
        """
        @summary 智能法务查询合同审查权益
        
        @param request: GetContractReviewBenefitRequest
        @return: GetContractReviewBenefitResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractReviewBenefitHeaders()
        return self.get_contract_review_benefit_with_options(request, headers, runtime)

    async def get_contract_review_benefit_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewBenefitRequest,
    ) -> dingtalkcontract__1__0_models.GetContractReviewBenefitResponse:
        """
        @summary 智能法务查询合同审查权益
        
        @param request: GetContractReviewBenefitRequest
        @return: GetContractReviewBenefitResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractReviewBenefitHeaders()
        return await self.get_contract_review_benefit_with_options_async(request, headers, runtime)

    def get_contract_review_result_with_options(
        self,
        tmp_req: dingtalkcontract__1__0_models.GetContractReviewResultRequest,
        headers: dingtalkcontract__1__0_models.GetContractReviewResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractReviewResultResponse:
        """
        @summary 智能法务查询合同审查结果
        
        @param tmp_req: GetContractReviewResultRequest
        @param headers: GetContractReviewResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractReviewResultResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.GetContractReviewResultShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.body):
            request.body_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.body, 'body', 'json')
        query = {}
        if not UtilClient.is_unset(request.body_shrink):
            query['body'] = request.body_shrink
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='GetContractReviewResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractReviewResultResponse(),
            self.execute(params, req, runtime)
        )

    async def get_contract_review_result_with_options_async(
        self,
        tmp_req: dingtalkcontract__1__0_models.GetContractReviewResultRequest,
        headers: dingtalkcontract__1__0_models.GetContractReviewResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractReviewResultResponse:
        """
        @summary 智能法务查询合同审查结果
        
        @param tmp_req: GetContractReviewResultRequest
        @param headers: GetContractReviewResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractReviewResultResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.GetContractReviewResultShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.body):
            request.body_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.body, 'body', 'json')
        query = {}
        if not UtilClient.is_unset(request.body_shrink):
            query['body'] = request.body_shrink
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='GetContractReviewResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractReviewResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_contract_review_result(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewResultRequest,
    ) -> dingtalkcontract__1__0_models.GetContractReviewResultResponse:
        """
        @summary 智能法务查询合同审查结果
        
        @param request: GetContractReviewResultRequest
        @return: GetContractReviewResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractReviewResultHeaders()
        return self.get_contract_review_result_with_options(request, headers, runtime)

    async def get_contract_review_result_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewResultRequest,
    ) -> dingtalkcontract__1__0_models.GetContractReviewResultResponse:
        """
        @summary 智能法务查询合同审查结果
        
        @param request: GetContractReviewResultRequest
        @return: GetContractReviewResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractReviewResultHeaders()
        return await self.get_contract_review_result_with_options_async(request, headers, runtime)

    def get_contract_review_results_with_options(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewResultsRequest,
        headers: dingtalkcontract__1__0_models.GetContractReviewResultsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractReviewResultsResponse:
        """
        @summary 获取合同的审查结果
        
        @param request: GetContractReviewResultsRequest
        @param headers: GetContractReviewResultsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractReviewResultsResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.review_id):
            query['review_id'] = request.review_id
        if not UtilClient.is_unset(request.session_id):
            query['session_id'] = request.session_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='GetContractReviewResults',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review/result',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractReviewResultsResponse(),
            self.execute(params, req, runtime)
        )

    async def get_contract_review_results_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewResultsRequest,
        headers: dingtalkcontract__1__0_models.GetContractReviewResultsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractReviewResultsResponse:
        """
        @summary 获取合同的审查结果
        
        @param request: GetContractReviewResultsRequest
        @param headers: GetContractReviewResultsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractReviewResultsResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.review_id):
            query['review_id'] = request.review_id
        if not UtilClient.is_unset(request.session_id):
            query['session_id'] = request.session_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='GetContractReviewResults',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review/result',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractReviewResultsResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_contract_review_results(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewResultsRequest,
    ) -> dingtalkcontract__1__0_models.GetContractReviewResultsResponse:
        """
        @summary 获取合同的审查结果
        
        @param request: GetContractReviewResultsRequest
        @return: GetContractReviewResultsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractReviewResultsHeaders()
        return self.get_contract_review_results_with_options(request, headers, runtime)

    async def get_contract_review_results_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewResultsRequest,
    ) -> dingtalkcontract__1__0_models.GetContractReviewResultsResponse:
        """
        @summary 获取合同的审查结果
        
        @param request: GetContractReviewResultsRequest
        @return: GetContractReviewResultsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractReviewResultsHeaders()
        return await self.get_contract_review_results_with_options_async(request, headers, runtime)

    def get_contract_review_status_with_options(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewStatusRequest,
        headers: dingtalkcontract__1__0_models.GetContractReviewStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractReviewStatusResponse:
        """
        @summary 获取合同的审查状态
        
        @param request: GetContractReviewStatusRequest
        @param headers: GetContractReviewStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractReviewStatusResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.review_id):
            query['review_id'] = request.review_id
        if not UtilClient.is_unset(request.session_id):
            query['session_id'] = request.session_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='GetContractReviewStatus',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review/status',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractReviewStatusResponse(),
            self.execute(params, req, runtime)
        )

    async def get_contract_review_status_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewStatusRequest,
        headers: dingtalkcontract__1__0_models.GetContractReviewStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractReviewStatusResponse:
        """
        @summary 获取合同的审查状态
        
        @param request: GetContractReviewStatusRequest
        @param headers: GetContractReviewStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractReviewStatusResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.review_id):
            query['review_id'] = request.review_id
        if not UtilClient.is_unset(request.session_id):
            query['session_id'] = request.session_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='GetContractReviewStatus',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review/status',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractReviewStatusResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_contract_review_status(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewStatusRequest,
    ) -> dingtalkcontract__1__0_models.GetContractReviewStatusResponse:
        """
        @summary 获取合同的审查状态
        
        @param request: GetContractReviewStatusRequest
        @return: GetContractReviewStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractReviewStatusHeaders()
        return self.get_contract_review_status_with_options(request, headers, runtime)

    async def get_contract_review_status_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractReviewStatusRequest,
    ) -> dingtalkcontract__1__0_models.GetContractReviewStatusResponse:
        """
        @summary 获取合同的审查状态
        
        @param request: GetContractReviewStatusRequest
        @return: GetContractReviewStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractReviewStatusHeaders()
        return await self.get_contract_review_status_with_options_async(request, headers, runtime)

    def get_contract_subject_risk_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.GetContractSubjectRiskResultRequest,
        headers: dingtalkcontract__1__0_models.GetContractSubjectRiskResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractSubjectRiskResultResponse:
        """
        @summary 获取合同主体风险结果
        
        @param request: GetContractSubjectRiskResultRequest
        @param headers: GetContractSubjectRiskResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractSubjectRiskResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.review_type):
            body['reviewType'] = request.review_type
        if not UtilClient.is_unset(request.task_id):
            body['taskId'] = request.task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetContractSubjectRiskResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getSubjectRiskResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractSubjectRiskResultResponse(),
            self.execute(params, req, runtime)
        )

    async def get_contract_subject_risk_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractSubjectRiskResultRequest,
        headers: dingtalkcontract__1__0_models.GetContractSubjectRiskResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetContractSubjectRiskResultResponse:
        """
        @summary 获取合同主体风险结果
        
        @param request: GetContractSubjectRiskResultRequest
        @param headers: GetContractSubjectRiskResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetContractSubjectRiskResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.review_type):
            body['reviewType'] = request.review_type
        if not UtilClient.is_unset(request.task_id):
            body['taskId'] = request.task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetContractSubjectRiskResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/review/getSubjectRiskResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetContractSubjectRiskResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_contract_subject_risk_result(
        self,
        request: dingtalkcontract__1__0_models.GetContractSubjectRiskResultRequest,
    ) -> dingtalkcontract__1__0_models.GetContractSubjectRiskResultResponse:
        """
        @summary 获取合同主体风险结果
        
        @param request: GetContractSubjectRiskResultRequest
        @return: GetContractSubjectRiskResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractSubjectRiskResultHeaders()
        return self.get_contract_subject_risk_result_with_options(request, headers, runtime)

    async def get_contract_subject_risk_result_async(
        self,
        request: dingtalkcontract__1__0_models.GetContractSubjectRiskResultRequest,
    ) -> dingtalkcontract__1__0_models.GetContractSubjectRiskResultResponse:
        """
        @summary 获取合同主体风险结果
        
        @param request: GetContractSubjectRiskResultRequest
        @return: GetContractSubjectRiskResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetContractSubjectRiskResultHeaders()
        return await self.get_contract_subject_risk_result_with_options_async(request, headers, runtime)

    def get_file_download_url_with_options(
        self,
        request: dingtalkcontract__1__0_models.GetFileDownloadUrlRequest,
        headers: dingtalkcontract__1__0_models.GetFileDownloadUrlHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetFileDownloadUrlResponse:
        """
        @summary 获取流程文件下载地址
        
        @param request: GetFileDownloadUrlRequest
        @param headers: GetFileDownloadUrlHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetFileDownloadUrlResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_flow_id):
            body['signFlowId'] = request.sign_flow_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetFileDownloadUrl',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/signFlow/files/downloadUrls',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetFileDownloadUrlResponse(),
            self.execute(params, req, runtime)
        )

    async def get_file_download_url_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.GetFileDownloadUrlRequest,
        headers: dingtalkcontract__1__0_models.GetFileDownloadUrlHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetFileDownloadUrlResponse:
        """
        @summary 获取流程文件下载地址
        
        @param request: GetFileDownloadUrlRequest
        @param headers: GetFileDownloadUrlHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetFileDownloadUrlResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_flow_id):
            body['signFlowId'] = request.sign_flow_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='GetFileDownloadUrl',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/signFlow/files/downloadUrls',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetFileDownloadUrlResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_file_download_url(
        self,
        request: dingtalkcontract__1__0_models.GetFileDownloadUrlRequest,
    ) -> dingtalkcontract__1__0_models.GetFileDownloadUrlResponse:
        """
        @summary 获取流程文件下载地址
        
        @param request: GetFileDownloadUrlRequest
        @return: GetFileDownloadUrlResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetFileDownloadUrlHeaders()
        return self.get_file_download_url_with_options(request, headers, runtime)

    async def get_file_download_url_async(
        self,
        request: dingtalkcontract__1__0_models.GetFileDownloadUrlRequest,
    ) -> dingtalkcontract__1__0_models.GetFileDownloadUrlResponse:
        """
        @summary 获取流程文件下载地址
        
        @param request: GetFileDownloadUrlRequest
        @return: GetFileDownloadUrlResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetFileDownloadUrlHeaders()
        return await self.get_file_download_url_with_options_async(request, headers, runtime)

    def get_review_checklist_with_options(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.GetReviewChecklistRequest,
        headers: dingtalkcontract__1__0_models.GetReviewChecklistHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetReviewChecklistResponse:
        """
        @summary 获取自定义审查清单
        
        @param request: GetReviewChecklistRequest
        @param headers: GetReviewChecklistHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetReviewChecklistResponse
        """
        UtilClient.validate_model(request)
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers
        )
        params = open_api_models.Params(
            action='GetReviewChecklist',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetReviewChecklistResponse(),
            self.execute(params, req, runtime)
        )

    async def get_review_checklist_with_options_async(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.GetReviewChecklistRequest,
        headers: dingtalkcontract__1__0_models.GetReviewChecklistHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.GetReviewChecklistResponse:
        """
        @summary 获取自定义审查清单
        
        @param request: GetReviewChecklistRequest
        @param headers: GetReviewChecklistHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetReviewChecklistResponse
        """
        UtilClient.validate_model(request)
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers
        )
        params = open_api_models.Params(
            action='GetReviewChecklist',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.GetReviewChecklistResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_review_checklist(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.GetReviewChecklistRequest,
    ) -> dingtalkcontract__1__0_models.GetReviewChecklistResponse:
        """
        @summary 获取自定义审查清单
        
        @param request: GetReviewChecklistRequest
        @return: GetReviewChecklistResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetReviewChecklistHeaders()
        return self.get_review_checklist_with_options(checklist_id, request, headers, runtime)

    async def get_review_checklist_async(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.GetReviewChecklistRequest,
    ) -> dingtalkcontract__1__0_models.GetReviewChecklistResponse:
        """
        @summary 获取自定义审查清单
        
        @param request: GetReviewChecklistRequest
        @return: GetReviewChecklistResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.GetReviewChecklistHeaders()
        return await self.get_review_checklist_with_options_async(checklist_id, request, headers, runtime)

    def list_review_checklists_with_options(
        self,
        request: dingtalkcontract__1__0_models.ListReviewChecklistsRequest,
        headers: dingtalkcontract__1__0_models.ListReviewChecklistsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.ListReviewChecklistsResponse:
        """
        @summary 列出企业审查清单
        
        @param request: ListReviewChecklistsRequest
        @param headers: ListReviewChecklistsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListReviewChecklistsResponse
        """
        UtilClient.validate_model(request)
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers
        )
        params = open_api_models.Params(
            action='ListReviewChecklists',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.ListReviewChecklistsResponse(),
            self.execute(params, req, runtime)
        )

    async def list_review_checklists_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.ListReviewChecklistsRequest,
        headers: dingtalkcontract__1__0_models.ListReviewChecklistsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.ListReviewChecklistsResponse:
        """
        @summary 列出企业审查清单
        
        @param request: ListReviewChecklistsRequest
        @param headers: ListReviewChecklistsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListReviewChecklistsResponse
        """
        UtilClient.validate_model(request)
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers
        )
        params = open_api_models.Params(
            action='ListReviewChecklists',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.ListReviewChecklistsResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_review_checklists(
        self,
        request: dingtalkcontract__1__0_models.ListReviewChecklistsRequest,
    ) -> dingtalkcontract__1__0_models.ListReviewChecklistsResponse:
        """
        @summary 列出企业审查清单
        
        @param request: ListReviewChecklistsRequest
        @return: ListReviewChecklistsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.ListReviewChecklistsHeaders()
        return self.list_review_checklists_with_options(request, headers, runtime)

    async def list_review_checklists_async(
        self,
        request: dingtalkcontract__1__0_models.ListReviewChecklistsRequest,
    ) -> dingtalkcontract__1__0_models.ListReviewChecklistsResponse:
        """
        @summary 列出企业审查清单
        
        @param request: ListReviewChecklistsRequest
        @return: ListReviewChecklistsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.ListReviewChecklistsHeaders()
        return await self.list_review_checklists_with_options_async(request, headers, runtime)

    def open_esign_free_trail_with_options(
        self,
        request: dingtalkcontract__1__0_models.OpenEsignFreeTrailRequest,
        headers: dingtalkcontract__1__0_models.OpenEsignFreeTrailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.OpenEsignFreeTrailResponse:
        """
        @summary 开通电子签免费试用
        
        @param request: OpenEsignFreeTrailRequest
        @param headers: OpenEsignFreeTrailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: OpenEsignFreeTrailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='OpenEsignFreeTrail',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/openEsignFreeTrail',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.OpenEsignFreeTrailResponse(),
            self.execute(params, req, runtime)
        )

    async def open_esign_free_trail_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.OpenEsignFreeTrailRequest,
        headers: dingtalkcontract__1__0_models.OpenEsignFreeTrailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.OpenEsignFreeTrailResponse:
        """
        @summary 开通电子签免费试用
        
        @param request: OpenEsignFreeTrailRequest
        @param headers: OpenEsignFreeTrailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: OpenEsignFreeTrailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='OpenEsignFreeTrail',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/openEsignFreeTrail',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.OpenEsignFreeTrailResponse(),
            await self.execute_async(params, req, runtime)
        )

    def open_esign_free_trail(
        self,
        request: dingtalkcontract__1__0_models.OpenEsignFreeTrailRequest,
    ) -> dingtalkcontract__1__0_models.OpenEsignFreeTrailResponse:
        """
        @summary 开通电子签免费试用
        
        @param request: OpenEsignFreeTrailRequest
        @return: OpenEsignFreeTrailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.OpenEsignFreeTrailHeaders()
        return self.open_esign_free_trail_with_options(request, headers, runtime)

    async def open_esign_free_trail_async(
        self,
        request: dingtalkcontract__1__0_models.OpenEsignFreeTrailRequest,
    ) -> dingtalkcontract__1__0_models.OpenEsignFreeTrailResponse:
        """
        @summary 开通电子签免费试用
        
        @param request: OpenEsignFreeTrailRequest
        @return: OpenEsignFreeTrailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.OpenEsignFreeTrailHeaders()
        return await self.open_esign_free_trail_with_options_async(request, headers, runtime)

    def query_advanced_contract_version_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryAdvancedContractVersionRequest,
        headers: dingtalkcontract__1__0_models.QueryAdvancedContractVersionHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryAdvancedContractVersionResponse:
        """
        @summary e签宝查询智能合同版本接口
        
        @param request: QueryAdvancedContractVersionRequest
        @param headers: QueryAdvancedContractVersionHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryAdvancedContractVersionResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryAdvancedContractVersion',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/versions/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryAdvancedContractVersionResponse(),
            self.execute(params, req, runtime)
        )

    async def query_advanced_contract_version_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryAdvancedContractVersionRequest,
        headers: dingtalkcontract__1__0_models.QueryAdvancedContractVersionHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryAdvancedContractVersionResponse:
        """
        @summary e签宝查询智能合同版本接口
        
        @param request: QueryAdvancedContractVersionRequest
        @param headers: QueryAdvancedContractVersionHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryAdvancedContractVersionResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryAdvancedContractVersion',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/versions/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryAdvancedContractVersionResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_advanced_contract_version(
        self,
        request: dingtalkcontract__1__0_models.QueryAdvancedContractVersionRequest,
    ) -> dingtalkcontract__1__0_models.QueryAdvancedContractVersionResponse:
        """
        @summary e签宝查询智能合同版本接口
        
        @param request: QueryAdvancedContractVersionRequest
        @return: QueryAdvancedContractVersionResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryAdvancedContractVersionHeaders()
        return self.query_advanced_contract_version_with_options(request, headers, runtime)

    async def query_advanced_contract_version_async(
        self,
        request: dingtalkcontract__1__0_models.QueryAdvancedContractVersionRequest,
    ) -> dingtalkcontract__1__0_models.QueryAdvancedContractVersionResponse:
        """
        @summary e签宝查询智能合同版本接口
        
        @param request: QueryAdvancedContractVersionRequest
        @return: QueryAdvancedContractVersionResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryAdvancedContractVersionHeaders()
        return await self.query_advanced_contract_version_with_options_async(request, headers, runtime)

    def query_contract_apps_compare_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsCompareResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractAppsCompareResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsCompareResultResponse:
        """
        @summary 查询合同比对结果
        
        @param request: QueryContractAppsCompareResultRequest
        @param headers: QueryContractAppsCompareResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractAppsCompareResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.compare_task_id):
            body['compareTaskId'] = request.compare_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractAppsCompareResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/comparisonResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractAppsCompareResultResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_apps_compare_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsCompareResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractAppsCompareResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsCompareResultResponse:
        """
        @summary 查询合同比对结果
        
        @param request: QueryContractAppsCompareResultRequest
        @param headers: QueryContractAppsCompareResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractAppsCompareResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.compare_task_id):
            body['compareTaskId'] = request.compare_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractAppsCompareResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/comparisonResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractAppsCompareResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_apps_compare_result(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsCompareResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsCompareResultResponse:
        """
        @summary 查询合同比对结果
        
        @param request: QueryContractAppsCompareResultRequest
        @return: QueryContractAppsCompareResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractAppsCompareResultHeaders()
        return self.query_contract_apps_compare_result_with_options(request, headers, runtime)

    async def query_contract_apps_compare_result_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsCompareResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsCompareResultResponse:
        """
        @summary 查询合同比对结果
        
        @param request: QueryContractAppsCompareResultRequest
        @return: QueryContractAppsCompareResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractAppsCompareResultHeaders()
        return await self.query_contract_apps_compare_result_with_options_async(request, headers, runtime)

    def query_contract_apps_extract_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsExtractResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractAppsExtractResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsExtractResultResponse:
        """
        @summary 查询合同提取结果
        
        @param request: QueryContractAppsExtractResultRequest
        @param headers: QueryContractAppsExtractResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractAppsExtractResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.extract_task_id):
            body['extractTaskId'] = request.extract_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractAppsExtractResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/extractResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractAppsExtractResultResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_apps_extract_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsExtractResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractAppsExtractResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsExtractResultResponse:
        """
        @summary 查询合同提取结果
        
        @param request: QueryContractAppsExtractResultRequest
        @param headers: QueryContractAppsExtractResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractAppsExtractResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.extract_task_id):
            body['extractTaskId'] = request.extract_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractAppsExtractResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/extractResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractAppsExtractResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_apps_extract_result(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsExtractResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsExtractResultResponse:
        """
        @summary 查询合同提取结果
        
        @param request: QueryContractAppsExtractResultRequest
        @return: QueryContractAppsExtractResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractAppsExtractResultHeaders()
        return self.query_contract_apps_extract_result_with_options(request, headers, runtime)

    async def query_contract_apps_extract_result_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsExtractResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsExtractResultResponse:
        """
        @summary 查询合同提取结果
        
        @param request: QueryContractAppsExtractResultRequest
        @return: QueryContractAppsExtractResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractAppsExtractResultHeaders()
        return await self.query_contract_apps_extract_result_with_options_async(request, headers, runtime)

    def query_contract_apps_review_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsReviewResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractAppsReviewResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsReviewResultResponse:
        """
        @summary 查询合同审查结果
        
        @param request: QueryContractAppsReviewResultRequest
        @param headers: QueryContractAppsReviewResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractAppsReviewResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.review_task_id):
            body['reviewTaskId'] = request.review_task_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractAppsReviewResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/reviewResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractAppsReviewResultResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_apps_review_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsReviewResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractAppsReviewResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsReviewResultResponse:
        """
        @summary 查询合同审查结果
        
        @param request: QueryContractAppsReviewResultRequest
        @param headers: QueryContractAppsReviewResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractAppsReviewResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.review_task_id):
            body['reviewTaskId'] = request.review_task_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractAppsReviewResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/reviewResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractAppsReviewResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_apps_review_result(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsReviewResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsReviewResultResponse:
        """
        @summary 查询合同审查结果
        
        @param request: QueryContractAppsReviewResultRequest
        @return: QueryContractAppsReviewResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractAppsReviewResultHeaders()
        return self.query_contract_apps_review_result_with_options(request, headers, runtime)

    async def query_contract_apps_review_result_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsReviewResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsReviewResultResponse:
        """
        @summary 查询合同审查结果
        
        @param request: QueryContractAppsReviewResultRequest
        @return: QueryContractAppsReviewResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractAppsReviewResultHeaders()
        return await self.query_contract_apps_review_result_with_options_async(request, headers, runtime)

    def query_contract_apps_terms_extract_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultResponse:
        """
        @summary 查询合同条款抽取结果
        
        @param request: QueryContractAppsTermsExtractResultRequest
        @param headers: QueryContractAppsTermsExtractResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractAppsTermsExtractResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.extract_task_id):
            body['extractTaskId'] = request.extract_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractAppsTermsExtractResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/termsExtractResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_apps_terms_extract_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultResponse:
        """
        @summary 查询合同条款抽取结果
        
        @param request: QueryContractAppsTermsExtractResultRequest
        @param headers: QueryContractAppsTermsExtractResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractAppsTermsExtractResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.extract_task_id):
            body['extractTaskId'] = request.extract_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractAppsTermsExtractResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/apps/termsExtractResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_apps_terms_extract_result(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultResponse:
        """
        @summary 查询合同条款抽取结果
        
        @param request: QueryContractAppsTermsExtractResultRequest
        @return: QueryContractAppsTermsExtractResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultHeaders()
        return self.query_contract_apps_terms_extract_result_with_options(request, headers, runtime)

    async def query_contract_apps_terms_extract_result_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultResponse:
        """
        @summary 查询合同条款抽取结果
        
        @param request: QueryContractAppsTermsExtractResultRequest
        @return: QueryContractAppsTermsExtractResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractAppsTermsExtractResultHeaders()
        return await self.query_contract_apps_terms_extract_result_with_options_async(request, headers, runtime)

    def query_contract_compare_list_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractCompareListRequest,
        headers: dingtalkcontract__1__0_models.QueryContractCompareListHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractCompareListResponse:
        """
        @summary 查询合同比对任务列表
        
        @param request: QueryContractCompareListRequest
        @param headers: QueryContractCompareListHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractCompareListResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.end_time):
            body['endTime'] = request.end_time
        if not UtilClient.is_unset(request.page_num):
            body['pageNum'] = request.page_num
        if not UtilClient.is_unset(request.page_size):
            body['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.start_time):
            body['startTime'] = request.start_time
        if not UtilClient.is_unset(request.status):
            body['status'] = request.status
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractCompareList',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/comparisonResults/queryList',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractCompareListResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_compare_list_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractCompareListRequest,
        headers: dingtalkcontract__1__0_models.QueryContractCompareListHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractCompareListResponse:
        """
        @summary 查询合同比对任务列表
        
        @param request: QueryContractCompareListRequest
        @param headers: QueryContractCompareListHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractCompareListResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.end_time):
            body['endTime'] = request.end_time
        if not UtilClient.is_unset(request.page_num):
            body['pageNum'] = request.page_num
        if not UtilClient.is_unset(request.page_size):
            body['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.start_time):
            body['startTime'] = request.start_time
        if not UtilClient.is_unset(request.status):
            body['status'] = request.status
        if not UtilClient.is_unset(request.union_id):
            body['unionId'] = request.union_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractCompareList',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/comparisonResults/queryList',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractCompareListResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_compare_list(
        self,
        request: dingtalkcontract__1__0_models.QueryContractCompareListRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractCompareListResponse:
        """
        @summary 查询合同比对任务列表
        
        @param request: QueryContractCompareListRequest
        @return: QueryContractCompareListResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractCompareListHeaders()
        return self.query_contract_compare_list_with_options(request, headers, runtime)

    async def query_contract_compare_list_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractCompareListRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractCompareListResponse:
        """
        @summary 查询合同比对任务列表
        
        @param request: QueryContractCompareListRequest
        @return: QueryContractCompareListResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractCompareListHeaders()
        return await self.query_contract_compare_list_with_options_async(request, headers, runtime)

    def query_contract_compare_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractCompareResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractCompareResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractCompareResultResponse:
        """
        @summary 查询合同比对结果
        
        @param request: QueryContractCompareResultRequest
        @param headers: QueryContractCompareResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractCompareResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.compare_task_id):
            body['compareTaskId'] = request.compare_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractCompareResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/comparisonResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractCompareResultResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_compare_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractCompareResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractCompareResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractCompareResultResponse:
        """
        @summary 查询合同比对结果
        
        @param request: QueryContractCompareResultRequest
        @param headers: QueryContractCompareResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractCompareResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.compare_task_id):
            body['compareTaskId'] = request.compare_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractCompareResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/comparisonResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractCompareResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_compare_result(
        self,
        request: dingtalkcontract__1__0_models.QueryContractCompareResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractCompareResultResponse:
        """
        @summary 查询合同比对结果
        
        @param request: QueryContractCompareResultRequest
        @return: QueryContractCompareResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractCompareResultHeaders()
        return self.query_contract_compare_result_with_options(request, headers, runtime)

    async def query_contract_compare_result_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractCompareResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractCompareResultResponse:
        """
        @summary 查询合同比对结果
        
        @param request: QueryContractCompareResultRequest
        @return: QueryContractCompareResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractCompareResultHeaders()
        return await self.query_contract_compare_result_with_options_async(request, headers, runtime)

    def query_contract_extract_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractExtractResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractExtractResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractExtractResultResponse:
        """
        @summary 查询合同提取结果
        
        @param request: QueryContractExtractResultRequest
        @param headers: QueryContractExtractResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractExtractResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.extract_task_id):
            body['extractTaskId'] = request.extract_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractExtractResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/extractResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractExtractResultResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_extract_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractExtractResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractExtractResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractExtractResultResponse:
        """
        @summary 查询合同提取结果
        
        @param request: QueryContractExtractResultRequest
        @param headers: QueryContractExtractResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractExtractResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.extract_task_id):
            body['extractTaskId'] = request.extract_task_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractExtractResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/extractResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractExtractResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_extract_result(
        self,
        request: dingtalkcontract__1__0_models.QueryContractExtractResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractExtractResultResponse:
        """
        @summary 查询合同提取结果
        
        @param request: QueryContractExtractResultRequest
        @return: QueryContractExtractResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractExtractResultHeaders()
        return self.query_contract_extract_result_with_options(request, headers, runtime)

    async def query_contract_extract_result_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractExtractResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractExtractResultResponse:
        """
        @summary 查询合同提取结果
        
        @param request: QueryContractExtractResultRequest
        @return: QueryContractExtractResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractExtractResultHeaders()
        return await self.query_contract_extract_result_with_options_async(request, headers, runtime)

    def query_contract_review_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractReviewResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractReviewResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractReviewResultResponse:
        """
        @summary 查询合同审查结果
        
        @param request: QueryContractReviewResultRequest
        @param headers: QueryContractReviewResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractReviewResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.review_task_id):
            body['reviewTaskId'] = request.review_task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractReviewResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/reviewResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractReviewResultResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_review_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractReviewResultRequest,
        headers: dingtalkcontract__1__0_models.QueryContractReviewResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractReviewResultResponse:
        """
        @summary 查询合同审查结果
        
        @param request: QueryContractReviewResultRequest
        @param headers: QueryContractReviewResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractReviewResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.review_task_id):
            body['reviewTaskId'] = request.review_task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryContractReviewResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/reviewResults/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractReviewResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_review_result(
        self,
        request: dingtalkcontract__1__0_models.QueryContractReviewResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractReviewResultResponse:
        """
        @summary 查询合同审查结果
        
        @param request: QueryContractReviewResultRequest
        @return: QueryContractReviewResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractReviewResultHeaders()
        return self.query_contract_review_result_with_options(request, headers, runtime)

    async def query_contract_review_result_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractReviewResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractReviewResultResponse:
        """
        @summary 查询合同审查结果
        
        @param request: QueryContractReviewResultRequest
        @return: QueryContractReviewResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractReviewResultHeaders()
        return await self.query_contract_review_result_with_options_async(request, headers, runtime)

    def query_contract_sign_info_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryContractSignInfoRequest,
        headers: dingtalkcontract__1__0_models.QueryContractSignInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractSignInfoResponse:
        """
        @summary 查询合同电子签相关信息
        
        @param request: QueryContractSignInfoRequest
        @param headers: QueryContractSignInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractSignInfoResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.contract_biz_id):
            query['contractBizId'] = request.contract_biz_id
        if not UtilClient.is_unset(request.corp_id):
            query['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.staff_id):
            query['staffId'] = request.staff_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='QueryContractSignInfo',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/queryContractSignInfo',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractSignInfoResponse(),
            self.execute(params, req, runtime)
        )

    async def query_contract_sign_info_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractSignInfoRequest,
        headers: dingtalkcontract__1__0_models.QueryContractSignInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryContractSignInfoResponse:
        """
        @summary 查询合同电子签相关信息
        
        @param request: QueryContractSignInfoRequest
        @param headers: QueryContractSignInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryContractSignInfoResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.contract_biz_id):
            query['contractBizId'] = request.contract_biz_id
        if not UtilClient.is_unset(request.corp_id):
            query['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.staff_id):
            query['staffId'] = request.staff_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='QueryContractSignInfo',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/queryContractSignInfo',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryContractSignInfoResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_contract_sign_info(
        self,
        request: dingtalkcontract__1__0_models.QueryContractSignInfoRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractSignInfoResponse:
        """
        @summary 查询合同电子签相关信息
        
        @param request: QueryContractSignInfoRequest
        @return: QueryContractSignInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractSignInfoHeaders()
        return self.query_contract_sign_info_with_options(request, headers, runtime)

    async def query_contract_sign_info_async(
        self,
        request: dingtalkcontract__1__0_models.QueryContractSignInfoRequest,
    ) -> dingtalkcontract__1__0_models.QueryContractSignInfoResponse:
        """
        @summary 查询合同电子签相关信息
        
        @param request: QueryContractSignInfoRequest
        @return: QueryContractSignInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryContractSignInfoHeaders()
        return await self.query_contract_sign_info_with_options_async(request, headers, runtime)

    def query_file_process_result_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryFileProcessResultRequest,
        headers: dingtalkcontract__1__0_models.QueryFileProcessResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryFileProcessResultResponse:
        """
        @summary 查询文件合成结果
        
        @param request: QueryFileProcessResultRequest
        @param headers: QueryFileProcessResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryFileProcessResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.render_task_id):
            body['renderTaskId'] = request.render_task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryFileProcessResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/template/file/queryResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryFileProcessResultResponse(),
            self.execute(params, req, runtime)
        )

    async def query_file_process_result_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryFileProcessResultRequest,
        headers: dingtalkcontract__1__0_models.QueryFileProcessResultHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryFileProcessResultResponse:
        """
        @summary 查询文件合成结果
        
        @param request: QueryFileProcessResultRequest
        @param headers: QueryFileProcessResultHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryFileProcessResultResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.render_task_id):
            body['renderTaskId'] = request.render_task_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryFileProcessResult',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/template/file/queryResult',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryFileProcessResultResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_file_process_result(
        self,
        request: dingtalkcontract__1__0_models.QueryFileProcessResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryFileProcessResultResponse:
        """
        @summary 查询文件合成结果
        
        @param request: QueryFileProcessResultRequest
        @return: QueryFileProcessResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryFileProcessResultHeaders()
        return self.query_file_process_result_with_options(request, headers, runtime)

    async def query_file_process_result_async(
        self,
        request: dingtalkcontract__1__0_models.QueryFileProcessResultRequest,
    ) -> dingtalkcontract__1__0_models.QueryFileProcessResultResponse:
        """
        @summary 查询文件合成结果
        
        @param request: QueryFileProcessResultRequest
        @return: QueryFileProcessResultResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryFileProcessResultHeaders()
        return await self.query_file_process_result_with_options_async(request, headers, runtime)

    def query_sign_flow_detail_with_options(
        self,
        request: dingtalkcontract__1__0_models.QuerySignFlowDetailRequest,
        headers: dingtalkcontract__1__0_models.QuerySignFlowDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QuerySignFlowDetailResponse:
        """
        @summary 查询签署流程详情
        
        @param request: QuerySignFlowDetailRequest
        @param headers: QuerySignFlowDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QuerySignFlowDetailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_flow_id):
            body['signFlowId'] = request.sign_flow_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QuerySignFlowDetail',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/signFlow/detail',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QuerySignFlowDetailResponse(),
            self.execute(params, req, runtime)
        )

    async def query_sign_flow_detail_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QuerySignFlowDetailRequest,
        headers: dingtalkcontract__1__0_models.QuerySignFlowDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QuerySignFlowDetailResponse:
        """
        @summary 查询签署流程详情
        
        @param request: QuerySignFlowDetailRequest
        @param headers: QuerySignFlowDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QuerySignFlowDetailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_flow_id):
            body['signFlowId'] = request.sign_flow_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QuerySignFlowDetail',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/signFlow/detail',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QuerySignFlowDetailResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_sign_flow_detail(
        self,
        request: dingtalkcontract__1__0_models.QuerySignFlowDetailRequest,
    ) -> dingtalkcontract__1__0_models.QuerySignFlowDetailResponse:
        """
        @summary 查询签署流程详情
        
        @param request: QuerySignFlowDetailRequest
        @return: QuerySignFlowDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QuerySignFlowDetailHeaders()
        return self.query_sign_flow_detail_with_options(request, headers, runtime)

    async def query_sign_flow_detail_async(
        self,
        request: dingtalkcontract__1__0_models.QuerySignFlowDetailRequest,
    ) -> dingtalkcontract__1__0_models.QuerySignFlowDetailResponse:
        """
        @summary 查询签署流程详情
        
        @param request: QuerySignFlowDetailRequest
        @return: QuerySignFlowDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QuerySignFlowDetailHeaders()
        return await self.query_sign_flow_detail_with_options_async(request, headers, runtime)

    def query_sign_task_with_options(
        self,
        request: dingtalkcontract__1__0_models.QuerySignTaskRequest,
        headers: dingtalkcontract__1__0_models.QuerySignTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QuerySignTaskResponse:
        """
        @summary 查询签署任务
        
        @param request: QuerySignTaskRequest
        @param headers: QuerySignTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QuerySignTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_flow_id):
            body['signFlowId'] = request.sign_flow_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QuerySignTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/signTask/detail',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QuerySignTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def query_sign_task_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QuerySignTaskRequest,
        headers: dingtalkcontract__1__0_models.QuerySignTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QuerySignTaskResponse:
        """
        @summary 查询签署任务
        
        @param request: QuerySignTaskRequest
        @param headers: QuerySignTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QuerySignTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_flow_id):
            body['bizFlowId'] = request.biz_flow_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.sign_flow_id):
            body['signFlowId'] = request.sign_flow_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QuerySignTask',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/signTask/detail',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QuerySignTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_sign_task(
        self,
        request: dingtalkcontract__1__0_models.QuerySignTaskRequest,
    ) -> dingtalkcontract__1__0_models.QuerySignTaskResponse:
        """
        @summary 查询签署任务
        
        @param request: QuerySignTaskRequest
        @return: QuerySignTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QuerySignTaskHeaders()
        return self.query_sign_task_with_options(request, headers, runtime)

    async def query_sign_task_async(
        self,
        request: dingtalkcontract__1__0_models.QuerySignTaskRequest,
    ) -> dingtalkcontract__1__0_models.QuerySignTaskResponse:
        """
        @summary 查询签署任务
        
        @param request: QuerySignTaskRequest
        @return: QuerySignTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QuerySignTaskHeaders()
        return await self.query_sign_task_with_options_async(request, headers, runtime)

    def query_subject_public_risk_with_options(
        self,
        request: dingtalkcontract__1__0_models.QuerySubjectPublicRiskRequest,
        headers: Dict[str, str],
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QuerySubjectPublicRiskResponse:
        """
        @summary 相对方企业风险查询
        
        @param request: QuerySubjectPublicRiskRequest
        @param headers: map
        @param runtime: runtime options for this request RuntimeOptions
        @return: QuerySubjectPublicRiskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.biz_id):
            query['bizId'] = request.biz_id
        if not UtilClient.is_unset(request.company_id):
            query['companyId'] = request.company_id
        if not UtilClient.is_unset(request.contract_amount):
            query['contractAmount'] = request.contract_amount
        if not UtilClient.is_unset(request.contract_type):
            query['contractType'] = request.contract_type
        if not UtilClient.is_unset(request.corp_id):
            query['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.credit_code):
            query['creditCode'] = request.credit_code
        if not UtilClient.is_unset(request.from_):
            query['from'] = request.from_
        if not UtilClient.is_unset(request.registration_number):
            query['registrationNumber'] = request.registration_number
        if not UtilClient.is_unset(request.staff_id):
            query['staffId'] = request.staff_id
        if not UtilClient.is_unset(request.subject_name):
            query['subjectName'] = request.subject_name
        req = open_api_models.OpenApiRequest(
            headers=headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='QuerySubjectPublicRisk',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/subjects/risks/query',
            method='POST',
            auth_type='Anonymous',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QuerySubjectPublicRiskResponse(),
            self.execute(params, req, runtime)
        )

    async def query_subject_public_risk_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QuerySubjectPublicRiskRequest,
        headers: Dict[str, str],
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QuerySubjectPublicRiskResponse:
        """
        @summary 相对方企业风险查询
        
        @param request: QuerySubjectPublicRiskRequest
        @param headers: map
        @param runtime: runtime options for this request RuntimeOptions
        @return: QuerySubjectPublicRiskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.biz_id):
            query['bizId'] = request.biz_id
        if not UtilClient.is_unset(request.company_id):
            query['companyId'] = request.company_id
        if not UtilClient.is_unset(request.contract_amount):
            query['contractAmount'] = request.contract_amount
        if not UtilClient.is_unset(request.contract_type):
            query['contractType'] = request.contract_type
        if not UtilClient.is_unset(request.corp_id):
            query['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.credit_code):
            query['creditCode'] = request.credit_code
        if not UtilClient.is_unset(request.from_):
            query['from'] = request.from_
        if not UtilClient.is_unset(request.registration_number):
            query['registrationNumber'] = request.registration_number
        if not UtilClient.is_unset(request.staff_id):
            query['staffId'] = request.staff_id
        if not UtilClient.is_unset(request.subject_name):
            query['subjectName'] = request.subject_name
        req = open_api_models.OpenApiRequest(
            headers=headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='QuerySubjectPublicRisk',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/subjects/risks/query',
            method='POST',
            auth_type='Anonymous',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QuerySubjectPublicRiskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_subject_public_risk(
        self,
        request: dingtalkcontract__1__0_models.QuerySubjectPublicRiskRequest,
    ) -> dingtalkcontract__1__0_models.QuerySubjectPublicRiskResponse:
        """
        @summary 相对方企业风险查询
        
        @param request: QuerySubjectPublicRiskRequest
        @return: QuerySubjectPublicRiskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = {}
        return self.query_subject_public_risk_with_options(request, headers, runtime)

    async def query_subject_public_risk_async(
        self,
        request: dingtalkcontract__1__0_models.QuerySubjectPublicRiskRequest,
    ) -> dingtalkcontract__1__0_models.QuerySubjectPublicRiskResponse:
        """
        @summary 相对方企业风险查询
        
        @param request: QuerySubjectPublicRiskRequest
        @return: QuerySubjectPublicRiskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = {}
        return await self.query_subject_public_risk_with_options_async(request, headers, runtime)

    def query_template_detail_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryTemplateDetailRequest,
        headers: dingtalkcontract__1__0_models.QueryTemplateDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryTemplateDetailResponse:
        """
        @summary 查询电子签模板详情
        
        @param request: QueryTemplateDetailRequest
        @param headers: QueryTemplateDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryTemplateDetailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.template_id):
            body['templateId'] = request.template_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryTemplateDetail',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/templates/detail',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryTemplateDetailResponse(),
            self.execute(params, req, runtime)
        )

    async def query_template_detail_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryTemplateDetailRequest,
        headers: dingtalkcontract__1__0_models.QueryTemplateDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryTemplateDetailResponse:
        """
        @summary 查询电子签模板详情
        
        @param request: QueryTemplateDetailRequest
        @param headers: QueryTemplateDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryTemplateDetailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.template_id):
            body['templateId'] = request.template_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryTemplateDetail',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/templates/detail',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryTemplateDetailResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_template_detail(
        self,
        request: dingtalkcontract__1__0_models.QueryTemplateDetailRequest,
    ) -> dingtalkcontract__1__0_models.QueryTemplateDetailResponse:
        """
        @summary 查询电子签模板详情
        
        @param request: QueryTemplateDetailRequest
        @return: QueryTemplateDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryTemplateDetailHeaders()
        return self.query_template_detail_with_options(request, headers, runtime)

    async def query_template_detail_async(
        self,
        request: dingtalkcontract__1__0_models.QueryTemplateDetailRequest,
    ) -> dingtalkcontract__1__0_models.QueryTemplateDetailResponse:
        """
        @summary 查询电子签模板详情
        
        @param request: QueryTemplateDetailRequest
        @return: QueryTemplateDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryTemplateDetailHeaders()
        return await self.query_template_detail_with_options_async(request, headers, runtime)

    def query_templates_with_options(
        self,
        request: dingtalkcontract__1__0_models.QueryTemplatesRequest,
        headers: dingtalkcontract__1__0_models.QueryTemplatesHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryTemplatesResponse:
        """
        @summary 查询电子签模板列表
        
        @param request: QueryTemplatesRequest
        @param headers: QueryTemplatesHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryTemplatesResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.company_id):
            body['companyId'] = request.company_id
        if not UtilClient.is_unset(request.company_name):
            body['companyName'] = request.company_name
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.page_number):
            body['pageNumber'] = request.page_number
        if not UtilClient.is_unset(request.page_size):
            body['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryTemplates',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/templates/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryTemplatesResponse(),
            self.execute(params, req, runtime)
        )

    async def query_templates_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.QueryTemplatesRequest,
        headers: dingtalkcontract__1__0_models.QueryTemplatesHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.QueryTemplatesResponse:
        """
        @summary 查询电子签模板列表
        
        @param request: QueryTemplatesRequest
        @param headers: QueryTemplatesHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryTemplatesResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.company_id):
            body['companyId'] = request.company_id
        if not UtilClient.is_unset(request.company_name):
            body['companyName'] = request.company_name
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.page_number):
            body['pageNumber'] = request.page_number
        if not UtilClient.is_unset(request.page_size):
            body['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='QueryTemplates',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/templates/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.QueryTemplatesResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_templates(
        self,
        request: dingtalkcontract__1__0_models.QueryTemplatesRequest,
    ) -> dingtalkcontract__1__0_models.QueryTemplatesResponse:
        """
        @summary 查询电子签模板列表
        
        @param request: QueryTemplatesRequest
        @return: QueryTemplatesResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryTemplatesHeaders()
        return self.query_templates_with_options(request, headers, runtime)

    async def query_templates_async(
        self,
        request: dingtalkcontract__1__0_models.QueryTemplatesRequest,
    ) -> dingtalkcontract__1__0_models.QueryTemplatesResponse:
        """
        @summary 查询电子签模板列表
        
        @param request: QueryTemplatesRequest
        @return: QueryTemplatesResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.QueryTemplatesHeaders()
        return await self.query_templates_with_options_async(request, headers, runtime)

    def search_file_keyword_positions_with_options(
        self,
        request: dingtalkcontract__1__0_models.SearchFileKeywordPositionsRequest,
        headers: dingtalkcontract__1__0_models.SearchFileKeywordPositionsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.SearchFileKeywordPositionsResponse:
        """
        @summary 查询文件关键字位置
        
        @param request: SearchFileKeywordPositionsRequest
        @param headers: SearchFileKeywordPositionsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SearchFileKeywordPositionsResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
        if not UtilClient.is_unset(request.file_name):
            body['fileName'] = request.file_name
        if not UtilClient.is_unset(request.file_size):
            body['fileSize'] = request.file_size
        if not UtilClient.is_unset(request.file_type):
            body['fileType'] = request.file_type
        if not UtilClient.is_unset(request.keyword):
            body['keyword'] = request.keyword
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.space_id):
            body['spaceId'] = request.space_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='SearchFileKeywordPositions',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/files/keywordPositions',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.SearchFileKeywordPositionsResponse(),
            self.execute(params, req, runtime)
        )

    async def search_file_keyword_positions_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.SearchFileKeywordPositionsRequest,
        headers: dingtalkcontract__1__0_models.SearchFileKeywordPositionsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.SearchFileKeywordPositionsResponse:
        """
        @summary 查询文件关键字位置
        
        @param request: SearchFileKeywordPositionsRequest
        @param headers: SearchFileKeywordPositionsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SearchFileKeywordPositionsResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
        if not UtilClient.is_unset(request.file_name):
            body['fileName'] = request.file_name
        if not UtilClient.is_unset(request.file_size):
            body['fileSize'] = request.file_size
        if not UtilClient.is_unset(request.file_type):
            body['fileType'] = request.file_type
        if not UtilClient.is_unset(request.keyword):
            body['keyword'] = request.keyword
        if not UtilClient.is_unset(request.request_id):
            body['requestId'] = request.request_id
        if not UtilClient.is_unset(request.space_id):
            body['spaceId'] = request.space_id
        if not UtilClient.is_unset(request.user_id):
            body['userId'] = request.user_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='SearchFileKeywordPositions',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/dingEsign/files/keywordPositions',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.SearchFileKeywordPositionsResponse(),
            await self.execute_async(params, req, runtime)
        )

    def search_file_keyword_positions(
        self,
        request: dingtalkcontract__1__0_models.SearchFileKeywordPositionsRequest,
    ) -> dingtalkcontract__1__0_models.SearchFileKeywordPositionsResponse:
        """
        @summary 查询文件关键字位置
        
        @param request: SearchFileKeywordPositionsRequest
        @return: SearchFileKeywordPositionsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.SearchFileKeywordPositionsHeaders()
        return self.search_file_keyword_positions_with_options(request, headers, runtime)

    async def search_file_keyword_positions_async(
        self,
        request: dingtalkcontract__1__0_models.SearchFileKeywordPositionsRequest,
    ) -> dingtalkcontract__1__0_models.SearchFileKeywordPositionsResponse:
        """
        @summary 查询文件关键字位置
        
        @param request: SearchFileKeywordPositionsRequest
        @return: SearchFileKeywordPositionsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.SearchFileKeywordPositionsHeaders()
        return await self.search_file_keyword_positions_with_options_async(request, headers, runtime)

    def send_contract_card_with_options(
        self,
        request: dingtalkcontract__1__0_models.SendContractCardRequest,
        headers: dingtalkcontract__1__0_models.SendContractCardHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.SendContractCardResponse:
        """
        @summary 发送合同相关卡片
        
        @param request: SendContractCardRequest
        @param headers: SendContractCardHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SendContractCardResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.card_type):
            body['cardType'] = request.card_type
        if not UtilClient.is_unset(request.contract_info):
            body['contractInfo'] = request.contract_info
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.process_instance_id):
            body['processInstanceId'] = request.process_instance_id
        if not UtilClient.is_unset(request.receive_groups):
            body['receiveGroups'] = request.receive_groups
        if not UtilClient.is_unset(request.receivers):
            body['receivers'] = request.receivers
        if not UtilClient.is_unset(request.sender):
            body['sender'] = request.sender
        if not UtilClient.is_unset(request.sync_single_chat):
            body['syncSingleChat'] = request.sync_single_chat
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='SendContractCard',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/cards/send',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.SendContractCardResponse(),
            self.execute(params, req, runtime)
        )

    async def send_contract_card_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.SendContractCardRequest,
        headers: dingtalkcontract__1__0_models.SendContractCardHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.SendContractCardResponse:
        """
        @summary 发送合同相关卡片
        
        @param request: SendContractCardRequest
        @param headers: SendContractCardHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SendContractCardResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.card_type):
            body['cardType'] = request.card_type
        if not UtilClient.is_unset(request.contract_info):
            body['contractInfo'] = request.contract_info
        if not UtilClient.is_unset(request.corp_id):
            body['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.extension):
            body['extension'] = request.extension
        if not UtilClient.is_unset(request.process_instance_id):
            body['processInstanceId'] = request.process_instance_id
        if not UtilClient.is_unset(request.receive_groups):
            body['receiveGroups'] = request.receive_groups
        if not UtilClient.is_unset(request.receivers):
            body['receivers'] = request.receivers
        if not UtilClient.is_unset(request.sender):
            body['sender'] = request.sender
        if not UtilClient.is_unset(request.sync_single_chat):
            body['syncSingleChat'] = request.sync_single_chat
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='SendContractCard',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/cards/send',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.SendContractCardResponse(),
            await self.execute_async(params, req, runtime)
        )

    def send_contract_card(
        self,
        request: dingtalkcontract__1__0_models.SendContractCardRequest,
    ) -> dingtalkcontract__1__0_models.SendContractCardResponse:
        """
        @summary 发送合同相关卡片
        
        @param request: SendContractCardRequest
        @return: SendContractCardResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.SendContractCardHeaders()
        return self.send_contract_card_with_options(request, headers, runtime)

    async def send_contract_card_async(
        self,
        request: dingtalkcontract__1__0_models.SendContractCardRequest,
    ) -> dingtalkcontract__1__0_models.SendContractCardResponse:
        """
        @summary 发送合同相关卡片
        
        @param request: SendContractCardRequest
        @return: SendContractCardResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.SendContractCardHeaders()
        return await self.send_contract_card_with_options_async(request, headers, runtime)

    def sync_sign_event_with_options(
        self,
        tmp_req: dingtalkcontract__1__0_models.SyncSignEventRequest,
        headers: dingtalkcontract__1__0_models.SyncSignEventHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.SyncSignEventResponse:
        """
        @summary 同步签署事件
        
        @param tmp_req: SyncSignEventRequest
        @param headers: SyncSignEventHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SyncSignEventResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.SyncSignEventShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.ext_info):
            request.ext_info_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.ext_info, 'extInfo', 'json')
        if not UtilClient.is_unset(tmp_req.seal_type):
            request.seal_type_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.seal_type, 'sealType', 'json')
        if not UtilClient.is_unset(tmp_req.sign_file_list):
            request.sign_file_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.sign_file_list, 'signFileList', 'json')
        query = {}
        if not UtilClient.is_unset(request.contract_biz_id):
            query['contractBizId'] = request.contract_biz_id
        if not UtilClient.is_unset(request.corp_id):
            query['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.ext_info_shrink):
            query['extInfo'] = request.ext_info_shrink
        if not UtilClient.is_unset(request.seal_type_shrink):
            query['sealType'] = request.seal_type_shrink
        if not UtilClient.is_unset(request.sign_date):
            query['signDate'] = request.sign_date
        if not UtilClient.is_unset(request.sign_file_list_shrink):
            query['signFileList'] = request.sign_file_list_shrink
        if not UtilClient.is_unset(request.staff_id):
            query['staffId'] = request.staff_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='SyncSignEvent',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/syncSignEvent',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.SyncSignEventResponse(),
            self.execute(params, req, runtime)
        )

    async def sync_sign_event_with_options_async(
        self,
        tmp_req: dingtalkcontract__1__0_models.SyncSignEventRequest,
        headers: dingtalkcontract__1__0_models.SyncSignEventHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.SyncSignEventResponse:
        """
        @summary 同步签署事件
        
        @param tmp_req: SyncSignEventRequest
        @param headers: SyncSignEventHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SyncSignEventResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.SyncSignEventShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.ext_info):
            request.ext_info_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.ext_info, 'extInfo', 'json')
        if not UtilClient.is_unset(tmp_req.seal_type):
            request.seal_type_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.seal_type, 'sealType', 'json')
        if not UtilClient.is_unset(tmp_req.sign_file_list):
            request.sign_file_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.sign_file_list, 'signFileList', 'json')
        query = {}
        if not UtilClient.is_unset(request.contract_biz_id):
            query['contractBizId'] = request.contract_biz_id
        if not UtilClient.is_unset(request.corp_id):
            query['corpId'] = request.corp_id
        if not UtilClient.is_unset(request.ext_info_shrink):
            query['extInfo'] = request.ext_info_shrink
        if not UtilClient.is_unset(request.seal_type_shrink):
            query['sealType'] = request.seal_type_shrink
        if not UtilClient.is_unset(request.sign_date):
            query['signDate'] = request.sign_date
        if not UtilClient.is_unset(request.sign_file_list_shrink):
            query['signFileList'] = request.sign_file_list_shrink
        if not UtilClient.is_unset(request.staff_id):
            query['staffId'] = request.staff_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query)
        )
        params = open_api_models.Params(
            action='SyncSignEvent',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/syncSignEvent',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.SyncSignEventResponse(),
            await self.execute_async(params, req, runtime)
        )

    def sync_sign_event(
        self,
        request: dingtalkcontract__1__0_models.SyncSignEventRequest,
    ) -> dingtalkcontract__1__0_models.SyncSignEventResponse:
        """
        @summary 同步签署事件
        
        @param request: SyncSignEventRequest
        @return: SyncSignEventResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.SyncSignEventHeaders()
        return self.sync_sign_event_with_options(request, headers, runtime)

    async def sync_sign_event_async(
        self,
        request: dingtalkcontract__1__0_models.SyncSignEventRequest,
    ) -> dingtalkcontract__1__0_models.SyncSignEventResponse:
        """
        @summary 同步签署事件
        
        @param request: SyncSignEventRequest
        @return: SyncSignEventResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.SyncSignEventHeaders()
        return await self.sync_sign_event_with_options_async(request, headers, runtime)

    def update_checklist_rule_with_options(
        self,
        checklist_id: str,
        rule_id: str,
        request: dingtalkcontract__1__0_models.UpdateChecklistRuleRequest,
        headers: dingtalkcontract__1__0_models.UpdateChecklistRuleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.UpdateChecklistRuleResponse:
        """
        @summary 修改更新审查清单里的自定义规则
        
        @param request: UpdateChecklistRuleRequest
        @param headers: UpdateChecklistRuleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateChecklistRuleResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corp_id'] = request.corp_id
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.risk_level):
            body['risk_level'] = request.risk_level
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateChecklistRule',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}/rules/{rule_id}',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.UpdateChecklistRuleResponse(),
            self.execute(params, req, runtime)
        )

    async def update_checklist_rule_with_options_async(
        self,
        checklist_id: str,
        rule_id: str,
        request: dingtalkcontract__1__0_models.UpdateChecklistRuleRequest,
        headers: dingtalkcontract__1__0_models.UpdateChecklistRuleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.UpdateChecklistRuleResponse:
        """
        @summary 修改更新审查清单里的自定义规则
        
        @param request: UpdateChecklistRuleRequest
        @param headers: UpdateChecklistRuleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateChecklistRuleResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corp_id'] = request.corp_id
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.risk_level):
            body['risk_level'] = request.risk_level
        if not UtilClient.is_unset(request.standpoint):
            body['standpoint'] = request.standpoint
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateChecklistRule',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}/rules/{rule_id}',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.UpdateChecklistRuleResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_checklist_rule(
        self,
        checklist_id: str,
        rule_id: str,
        request: dingtalkcontract__1__0_models.UpdateChecklistRuleRequest,
    ) -> dingtalkcontract__1__0_models.UpdateChecklistRuleResponse:
        """
        @summary 修改更新审查清单里的自定义规则
        
        @param request: UpdateChecklistRuleRequest
        @return: UpdateChecklistRuleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.UpdateChecklistRuleHeaders()
        return self.update_checklist_rule_with_options(checklist_id, rule_id, request, headers, runtime)

    async def update_checklist_rule_async(
        self,
        checklist_id: str,
        rule_id: str,
        request: dingtalkcontract__1__0_models.UpdateChecklistRuleRequest,
    ) -> dingtalkcontract__1__0_models.UpdateChecklistRuleResponse:
        """
        @summary 修改更新审查清单里的自定义规则
        
        @param request: UpdateChecklistRuleRequest
        @return: UpdateChecklistRuleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.UpdateChecklistRuleHeaders()
        return await self.update_checklist_rule_with_options_async(checklist_id, rule_id, request, headers, runtime)

    def update_review_checklist_with_options(
        self,
        checklist_id: str,
        tmp_req: dingtalkcontract__1__0_models.UpdateReviewChecklistRequest,
        headers: dingtalkcontract__1__0_models.UpdateReviewChecklistHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.UpdateReviewChecklistResponse:
        """
        @summary 更新修改自定义审查清单
        
        @param tmp_req: UpdateReviewChecklistRequest
        @param headers: UpdateReviewChecklistHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateReviewChecklistResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.UpdateReviewChecklistShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.rules):
            request.rules_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.rules, 'rules', 'json')
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corp_id'] = request.corp_id
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.rules_shrink):
            body['rules'] = request.rules_shrink
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateReviewChecklist',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.UpdateReviewChecklistResponse(),
            self.execute(params, req, runtime)
        )

    async def update_review_checklist_with_options_async(
        self,
        checklist_id: str,
        tmp_req: dingtalkcontract__1__0_models.UpdateReviewChecklistRequest,
        headers: dingtalkcontract__1__0_models.UpdateReviewChecklistHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.UpdateReviewChecklistResponse:
        """
        @summary 更新修改自定义审查清单
        
        @param tmp_req: UpdateReviewChecklistRequest
        @param headers: UpdateReviewChecklistHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateReviewChecklistResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkcontract__1__0_models.UpdateReviewChecklistShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.rules):
            request.rules_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.rules, 'rules', 'json')
        body = {}
        if not UtilClient.is_unset(request.corp_id):
            body['corp_id'] = request.corp_id
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.rules_shrink):
            body['rules'] = request.rules_shrink
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateReviewChecklist',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review-rules/checklists/{checklist_id}',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.UpdateReviewChecklistResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_review_checklist(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.UpdateReviewChecklistRequest,
    ) -> dingtalkcontract__1__0_models.UpdateReviewChecklistResponse:
        """
        @summary 更新修改自定义审查清单
        
        @param request: UpdateReviewChecklistRequest
        @return: UpdateReviewChecklistResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.UpdateReviewChecklistHeaders()
        return self.update_review_checklist_with_options(checklist_id, request, headers, runtime)

    async def update_review_checklist_async(
        self,
        checklist_id: str,
        request: dingtalkcontract__1__0_models.UpdateReviewChecklistRequest,
    ) -> dingtalkcontract__1__0_models.UpdateReviewChecklistResponse:
        """
        @summary 更新修改自定义审查清单
        
        @param request: UpdateReviewChecklistRequest
        @return: UpdateReviewChecklistResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.UpdateReviewChecklistHeaders()
        return await self.update_review_checklist_with_options_async(checklist_id, request, headers, runtime)

    def upload_contract_review_by_url_with_options(
        self,
        request: dingtalkcontract__1__0_models.UploadContractReviewByUrlRequest,
        headers: dingtalkcontract__1__0_models.UploadContractReviewByUrlHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.UploadContractReviewByUrlResponse:
        """
        @summary 用户上传合同文件，发起解析
        
        @param request: UploadContractReviewByUrlRequest
        @param headers: UploadContractReviewByUrlHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UploadContractReviewByUrlResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_url):
            body['file_url'] = request.file_url
        if not UtilClient.is_unset(request.filename):
            body['filename'] = request.filename
        if not UtilClient.is_unset(request.session_id):
            body['session_id'] = request.session_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UploadContractReviewByUrl',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review/upload-by-url',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.UploadContractReviewByUrlResponse(),
            self.execute(params, req, runtime)
        )

    async def upload_contract_review_by_url_with_options_async(
        self,
        request: dingtalkcontract__1__0_models.UploadContractReviewByUrlRequest,
        headers: dingtalkcontract__1__0_models.UploadContractReviewByUrlHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkcontract__1__0_models.UploadContractReviewByUrlResponse:
        """
        @summary 用户上传合同文件，发起解析
        
        @param request: UploadContractReviewByUrlRequest
        @param headers: UploadContractReviewByUrlHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UploadContractReviewByUrlResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.file_url):
            body['file_url'] = request.file_url
        if not UtilClient.is_unset(request.filename):
            body['filename'] = request.filename
        if not UtilClient.is_unset(request.session_id):
            body['session_id'] = request.session_id
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UploadContractReviewByUrl',
            version='contract_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/contract/api/review/upload-by-url',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkcontract__1__0_models.UploadContractReviewByUrlResponse(),
            await self.execute_async(params, req, runtime)
        )

    def upload_contract_review_by_url(
        self,
        request: dingtalkcontract__1__0_models.UploadContractReviewByUrlRequest,
    ) -> dingtalkcontract__1__0_models.UploadContractReviewByUrlResponse:
        """
        @summary 用户上传合同文件，发起解析
        
        @param request: UploadContractReviewByUrlRequest
        @return: UploadContractReviewByUrlResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.UploadContractReviewByUrlHeaders()
        return self.upload_contract_review_by_url_with_options(request, headers, runtime)

    async def upload_contract_review_by_url_async(
        self,
        request: dingtalkcontract__1__0_models.UploadContractReviewByUrlRequest,
    ) -> dingtalkcontract__1__0_models.UploadContractReviewByUrlResponse:
        """
        @summary 用户上传合同文件，发起解析
        
        @param request: UploadContractReviewByUrlRequest
        @return: UploadContractReviewByUrlResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkcontract__1__0_models.UploadContractReviewByUrlHeaders()
        return await self.upload_contract_review_by_url_with_options_async(request, headers, runtime)
