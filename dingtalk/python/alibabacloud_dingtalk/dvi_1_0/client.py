# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from Tea.core import TeaCore

from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi import models as open_api_models
from alibabacloud_gateway_dingtalk.client import Client as GatewayClientClient
from alibabacloud_tea_util.client import Client as UtilClient
from alibabacloud_dingtalk.dvi_1_0 import models as dingtalkdvi__1__0_models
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

    def batch_query_a1industry_device_binding_with_options(
        self,
        request: dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingRequest,
        headers: dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingResponse:
        """
        @summary 批量查询行业应用范围内 A1 设备绑定关系
        
        @param request: BatchQueryA1IndustryDeviceBindingRequest
        @param headers: BatchQueryA1IndustryDeviceBindingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: BatchQueryA1IndustryDeviceBindingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.sn_list):
            body['snList'] = request.sn_list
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
            action='BatchQueryA1IndustryDeviceBinding',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/industry/devices/binding/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingResponse(),
            self.execute(params, req, runtime)
        )

    async def batch_query_a1industry_device_binding_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingRequest,
        headers: dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingResponse:
        """
        @summary 批量查询行业应用范围内 A1 设备绑定关系
        
        @param request: BatchQueryA1IndustryDeviceBindingRequest
        @param headers: BatchQueryA1IndustryDeviceBindingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: BatchQueryA1IndustryDeviceBindingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.sn_list):
            body['snList'] = request.sn_list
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
            action='BatchQueryA1IndustryDeviceBinding',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/industry/devices/binding/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingResponse(),
            await self.execute_async(params, req, runtime)
        )

    def batch_query_a1industry_device_binding(
        self,
        request: dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingRequest,
    ) -> dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingResponse:
        """
        @summary 批量查询行业应用范围内 A1 设备绑定关系
        
        @param request: BatchQueryA1IndustryDeviceBindingRequest
        @return: BatchQueryA1IndustryDeviceBindingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingHeaders()
        return self.batch_query_a1industry_device_binding_with_options(request, headers, runtime)

    async def batch_query_a1industry_device_binding_async(
        self,
        request: dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingRequest,
    ) -> dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingResponse:
        """
        @summary 批量查询行业应用范围内 A1 设备绑定关系
        
        @param request: BatchQueryA1IndustryDeviceBindingRequest
        @return: BatchQueryA1IndustryDeviceBindingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.BatchQueryA1IndustryDeviceBindingHeaders()
        return await self.batch_query_a1industry_device_binding_with_options_async(request, headers, runtime)

    def batch_query_user_device_status_with_options(
        self,
        request: dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusRequest,
        headers: dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusResponse:
        """
        @summary 按 userId 列表批量查询用户绑定设备的状态
        
        @param request: BatchQueryUserDeviceStatusRequest
        @param headers: BatchQueryUserDeviceStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: BatchQueryUserDeviceStatusResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.user_id_list):
            body['userIdList'] = request.user_id_list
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
            action='BatchQueryUserDeviceStatus',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/batchQueryUserDeviceStatus',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusResponse(),
            self.execute(params, req, runtime)
        )

    async def batch_query_user_device_status_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusRequest,
        headers: dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusResponse:
        """
        @summary 按 userId 列表批量查询用户绑定设备的状态
        
        @param request: BatchQueryUserDeviceStatusRequest
        @param headers: BatchQueryUserDeviceStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: BatchQueryUserDeviceStatusResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.user_id_list):
            body['userIdList'] = request.user_id_list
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
            action='BatchQueryUserDeviceStatus',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/batchQueryUserDeviceStatus',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusResponse(),
            await self.execute_async(params, req, runtime)
        )

    def batch_query_user_device_status(
        self,
        request: dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusRequest,
    ) -> dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusResponse:
        """
        @summary 按 userId 列表批量查询用户绑定设备的状态
        
        @param request: BatchQueryUserDeviceStatusRequest
        @return: BatchQueryUserDeviceStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusHeaders()
        return self.batch_query_user_device_status_with_options(request, headers, runtime)

    async def batch_query_user_device_status_async(
        self,
        request: dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusRequest,
    ) -> dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusResponse:
        """
        @summary 按 userId 列表批量查询用户绑定设备的状态
        
        @param request: BatchQueryUserDeviceStatusRequest
        @return: BatchQueryUserDeviceStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.BatchQueryUserDeviceStatusHeaders()
        return await self.batch_query_user_device_status_with_options_async(request, headers, runtime)

    def batch_update_device_cut_customer_switch_with_options(
        self,
        tmp_req: dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchRequest,
        headers: dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchResponse:
        """
        @summary 批量设置设备的切客开关状态
        
        @param tmp_req: BatchUpdateDeviceCutCustomerSwitchRequest
        @param headers: BatchUpdateDeviceCutCustomerSwitchHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: BatchUpdateDeviceCutCustomerSwitchResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.sn_list):
            request.sn_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.sn_list, 'snList', 'json')
        query = {}
        if not UtilClient.is_unset(request.enabled):
            query['enabled'] = request.enabled
        if not UtilClient.is_unset(request.sn_list_shrink):
            query['snList'] = request.sn_list_shrink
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
            action='BatchUpdateDeviceCutCustomerSwitch',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/cutcustomer/switch',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchResponse(),
            self.execute(params, req, runtime)
        )

    async def batch_update_device_cut_customer_switch_with_options_async(
        self,
        tmp_req: dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchRequest,
        headers: dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchResponse:
        """
        @summary 批量设置设备的切客开关状态
        
        @param tmp_req: BatchUpdateDeviceCutCustomerSwitchRequest
        @param headers: BatchUpdateDeviceCutCustomerSwitchHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: BatchUpdateDeviceCutCustomerSwitchResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.sn_list):
            request.sn_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.sn_list, 'snList', 'json')
        query = {}
        if not UtilClient.is_unset(request.enabled):
            query['enabled'] = request.enabled
        if not UtilClient.is_unset(request.sn_list_shrink):
            query['snList'] = request.sn_list_shrink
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
            action='BatchUpdateDeviceCutCustomerSwitch',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/cutcustomer/switch',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchResponse(),
            await self.execute_async(params, req, runtime)
        )

    def batch_update_device_cut_customer_switch(
        self,
        request: dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchRequest,
    ) -> dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchResponse:
        """
        @summary 批量设置设备的切客开关状态
        
        @param request: BatchUpdateDeviceCutCustomerSwitchRequest
        @return: BatchUpdateDeviceCutCustomerSwitchResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchHeaders()
        return self.batch_update_device_cut_customer_switch_with_options(request, headers, runtime)

    async def batch_update_device_cut_customer_switch_async(
        self,
        request: dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchRequest,
    ) -> dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchResponse:
        """
        @summary 批量设置设备的切客开关状态
        
        @param request: BatchUpdateDeviceCutCustomerSwitchRequest
        @return: BatchUpdateDeviceCutCustomerSwitchResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.BatchUpdateDeviceCutCustomerSwitchHeaders()
        return await self.batch_update_device_cut_customer_switch_with_options_async(request, headers, runtime)

    def bind_kanjian_record_task_with_options(
        self,
        request: dingtalkdvi__1__0_models.BindKanjianRecordTaskRequest,
        headers: dingtalkdvi__1__0_models.BindKanjianRecordTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.BindKanjianRecordTaskResponse:
        """
        @summary 看鉴记录绑定主任务进行AI分析
        
        @param request: BindKanjianRecordTaskRequest
        @param headers: BindKanjianRecordTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: BindKanjianRecordTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.main_task_id):
            body['mainTaskId'] = request.main_task_id
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.record_id):
            body['recordId'] = request.record_id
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
            action='BindKanjianRecordTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/task',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.BindKanjianRecordTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def bind_kanjian_record_task_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.BindKanjianRecordTaskRequest,
        headers: dingtalkdvi__1__0_models.BindKanjianRecordTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.BindKanjianRecordTaskResponse:
        """
        @summary 看鉴记录绑定主任务进行AI分析
        
        @param request: BindKanjianRecordTaskRequest
        @param headers: BindKanjianRecordTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: BindKanjianRecordTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.main_task_id):
            body['mainTaskId'] = request.main_task_id
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.record_id):
            body['recordId'] = request.record_id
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
            action='BindKanjianRecordTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/task',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.BindKanjianRecordTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def bind_kanjian_record_task(
        self,
        request: dingtalkdvi__1__0_models.BindKanjianRecordTaskRequest,
    ) -> dingtalkdvi__1__0_models.BindKanjianRecordTaskResponse:
        """
        @summary 看鉴记录绑定主任务进行AI分析
        
        @param request: BindKanjianRecordTaskRequest
        @return: BindKanjianRecordTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.BindKanjianRecordTaskHeaders()
        return self.bind_kanjian_record_task_with_options(request, headers, runtime)

    async def bind_kanjian_record_task_async(
        self,
        request: dingtalkdvi__1__0_models.BindKanjianRecordTaskRequest,
    ) -> dingtalkdvi__1__0_models.BindKanjianRecordTaskResponse:
        """
        @summary 看鉴记录绑定主任务进行AI分析
        
        @param request: BindKanjianRecordTaskRequest
        @return: BindKanjianRecordTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.BindKanjianRecordTaskHeaders()
        return await self.bind_kanjian_record_task_with_options_async(request, headers, runtime)

    def control_recording_with_options(
        self,
        request: dingtalkdvi__1__0_models.ControlRecordingRequest,
        headers: dingtalkdvi__1__0_models.ControlRecordingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ControlRecordingResponse:
        """
        @summary 设备录音启停控制
        
        @param request: ControlRecordingRequest
        @param headers: ControlRecordingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ControlRecordingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.action):
            body['action'] = request.action
        if not UtilClient.is_unset(request.agree):
            body['agree'] = request.agree
        if not UtilClient.is_unset(request.out_biz_data):
            body['outBizData'] = request.out_biz_data
        if not UtilClient.is_unset(request.team_code):
            body['teamCode'] = request.team_code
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
            action='ControlRecording',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/control',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ControlRecordingResponse(),
            self.execute(params, req, runtime)
        )

    async def control_recording_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ControlRecordingRequest,
        headers: dingtalkdvi__1__0_models.ControlRecordingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ControlRecordingResponse:
        """
        @summary 设备录音启停控制
        
        @param request: ControlRecordingRequest
        @param headers: ControlRecordingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ControlRecordingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.action):
            body['action'] = request.action
        if not UtilClient.is_unset(request.agree):
            body['agree'] = request.agree
        if not UtilClient.is_unset(request.out_biz_data):
            body['outBizData'] = request.out_biz_data
        if not UtilClient.is_unset(request.team_code):
            body['teamCode'] = request.team_code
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
            action='ControlRecording',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/control',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ControlRecordingResponse(),
            await self.execute_async(params, req, runtime)
        )

    def control_recording(
        self,
        request: dingtalkdvi__1__0_models.ControlRecordingRequest,
    ) -> dingtalkdvi__1__0_models.ControlRecordingResponse:
        """
        @summary 设备录音启停控制
        
        @param request: ControlRecordingRequest
        @return: ControlRecordingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ControlRecordingHeaders()
        return self.control_recording_with_options(request, headers, runtime)

    async def control_recording_async(
        self,
        request: dingtalkdvi__1__0_models.ControlRecordingRequest,
    ) -> dingtalkdvi__1__0_models.ControlRecordingResponse:
        """
        @summary 设备录音启停控制
        
        @param request: ControlRecordingRequest
        @return: ControlRecordingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ControlRecordingHeaders()
        return await self.control_recording_with_options_async(request, headers, runtime)

    def create_asr_transcription_with_options(
        self,
        request: dingtalkdvi__1__0_models.CreateAsrTranscriptionRequest,
        headers: dingtalkdvi__1__0_models.CreateAsrTranscriptionHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.CreateAsrTranscriptionResponse:
        """
        @summary 创建ASR离线转写任务
        
        @param request: CreateAsrTranscriptionRequest
        @param headers: CreateAsrTranscriptionHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateAsrTranscriptionResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_key):
            body['bizKey'] = request.biz_key
        if not UtilClient.is_unset(request.phrases):
            body['phrases'] = request.phrases
        if not UtilClient.is_unset(request.url):
            body['url'] = request.url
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
            action='CreateAsrTranscription',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/asr/transcriptions',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.CreateAsrTranscriptionResponse(),
            self.execute(params, req, runtime)
        )

    async def create_asr_transcription_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.CreateAsrTranscriptionRequest,
        headers: dingtalkdvi__1__0_models.CreateAsrTranscriptionHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.CreateAsrTranscriptionResponse:
        """
        @summary 创建ASR离线转写任务
        
        @param request: CreateAsrTranscriptionRequest
        @param headers: CreateAsrTranscriptionHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateAsrTranscriptionResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_key):
            body['bizKey'] = request.biz_key
        if not UtilClient.is_unset(request.phrases):
            body['phrases'] = request.phrases
        if not UtilClient.is_unset(request.url):
            body['url'] = request.url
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
            action='CreateAsrTranscription',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/asr/transcriptions',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.CreateAsrTranscriptionResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_asr_transcription(
        self,
        request: dingtalkdvi__1__0_models.CreateAsrTranscriptionRequest,
    ) -> dingtalkdvi__1__0_models.CreateAsrTranscriptionResponse:
        """
        @summary 创建ASR离线转写任务
        
        @param request: CreateAsrTranscriptionRequest
        @return: CreateAsrTranscriptionResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.CreateAsrTranscriptionHeaders()
        return self.create_asr_transcription_with_options(request, headers, runtime)

    async def create_asr_transcription_async(
        self,
        request: dingtalkdvi__1__0_models.CreateAsrTranscriptionRequest,
    ) -> dingtalkdvi__1__0_models.CreateAsrTranscriptionResponse:
        """
        @summary 创建ASR离线转写任务
        
        @param request: CreateAsrTranscriptionRequest
        @return: CreateAsrTranscriptionResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.CreateAsrTranscriptionHeaders()
        return await self.create_asr_transcription_with_options_async(request, headers, runtime)

    def create_kanjian_task_with_options(
        self,
        request: dingtalkdvi__1__0_models.CreateKanjianTaskRequest,
        headers: dingtalkdvi__1__0_models.CreateKanjianTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.CreateKanjianTaskResponse:
        """
        @summary 创建看鉴任务
        
        @param request: CreateKanjianTaskRequest
        @param headers: CreateKanjianTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateKanjianTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.admin_user_ids):
            body['adminUserIds'] = request.admin_user_ids
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.executor_user_ids):
            body['executorUserIds'] = request.executor_user_ids
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.report_content):
            body['reportContent'] = request.report_content
        if not UtilClient.is_unset(request.report_fields):
            body['reportFields'] = request.report_fields
        if not UtilClient.is_unset(request.sub_tasks):
            body['subTasks'] = request.sub_tasks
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
            action='CreateKanjianTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.CreateKanjianTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_kanjian_task_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.CreateKanjianTaskRequest,
        headers: dingtalkdvi__1__0_models.CreateKanjianTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.CreateKanjianTaskResponse:
        """
        @summary 创建看鉴任务
        
        @param request: CreateKanjianTaskRequest
        @param headers: CreateKanjianTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateKanjianTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.admin_user_ids):
            body['adminUserIds'] = request.admin_user_ids
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.executor_user_ids):
            body['executorUserIds'] = request.executor_user_ids
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.report_content):
            body['reportContent'] = request.report_content
        if not UtilClient.is_unset(request.report_fields):
            body['reportFields'] = request.report_fields
        if not UtilClient.is_unset(request.sub_tasks):
            body['subTasks'] = request.sub_tasks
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
            action='CreateKanjianTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.CreateKanjianTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_kanjian_task(
        self,
        request: dingtalkdvi__1__0_models.CreateKanjianTaskRequest,
    ) -> dingtalkdvi__1__0_models.CreateKanjianTaskResponse:
        """
        @summary 创建看鉴任务
        
        @param request: CreateKanjianTaskRequest
        @return: CreateKanjianTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.CreateKanjianTaskHeaders()
        return self.create_kanjian_task_with_options(request, headers, runtime)

    async def create_kanjian_task_async(
        self,
        request: dingtalkdvi__1__0_models.CreateKanjianTaskRequest,
    ) -> dingtalkdvi__1__0_models.CreateKanjianTaskResponse:
        """
        @summary 创建看鉴任务
        
        @param request: CreateKanjianTaskRequest
        @return: CreateKanjianTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.CreateKanjianTaskHeaders()
        return await self.create_kanjian_task_with_options_async(request, headers, runtime)

    def create_recording_schedule_with_options(
        self,
        request: dingtalkdvi__1__0_models.CreateRecordingScheduleRequest,
        headers: dingtalkdvi__1__0_models.CreateRecordingScheduleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.CreateRecordingScheduleResponse:
        """
        @summary 创建录制计划
        
        @param request: CreateRecordingScheduleRequest
        @param headers: CreateRecordingScheduleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateRecordingScheduleResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.schedules):
            body['schedules'] = request.schedules
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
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
            action='CreateRecordingSchedule',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/schedules',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.CreateRecordingScheduleResponse(),
            self.execute(params, req, runtime)
        )

    async def create_recording_schedule_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.CreateRecordingScheduleRequest,
        headers: dingtalkdvi__1__0_models.CreateRecordingScheduleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.CreateRecordingScheduleResponse:
        """
        @summary 创建录制计划
        
        @param request: CreateRecordingScheduleRequest
        @param headers: CreateRecordingScheduleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateRecordingScheduleResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.schedules):
            body['schedules'] = request.schedules
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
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
            action='CreateRecordingSchedule',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/schedules',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.CreateRecordingScheduleResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_recording_schedule(
        self,
        request: dingtalkdvi__1__0_models.CreateRecordingScheduleRequest,
    ) -> dingtalkdvi__1__0_models.CreateRecordingScheduleResponse:
        """
        @summary 创建录制计划
        
        @param request: CreateRecordingScheduleRequest
        @return: CreateRecordingScheduleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.CreateRecordingScheduleHeaders()
        return self.create_recording_schedule_with_options(request, headers, runtime)

    async def create_recording_schedule_async(
        self,
        request: dingtalkdvi__1__0_models.CreateRecordingScheduleRequest,
    ) -> dingtalkdvi__1__0_models.CreateRecordingScheduleResponse:
        """
        @summary 创建录制计划
        
        @param request: CreateRecordingScheduleRequest
        @return: CreateRecordingScheduleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.CreateRecordingScheduleHeaders()
        return await self.create_recording_schedule_with_options_async(request, headers, runtime)

    def create_team_with_options(
        self,
        request: dingtalkdvi__1__0_models.CreateTeamRequest,
        headers: dingtalkdvi__1__0_models.CreateTeamHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.CreateTeamResponse:
        """
        @summary 创建团队
        
        @param request: CreateTeamRequest
        @param headers: CreateTeamHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTeamResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.admin_user_ids):
            body['adminUserIds'] = request.admin_user_ids
        if not UtilClient.is_unset(request.dialect_code):
            body['dialectCode'] = request.dialect_code
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.parent_team_code):
            body['parentTeamCode'] = request.parent_team_code
        if not UtilClient.is_unset(request.scene_codes):
            body['sceneCodes'] = request.scene_codes
        if not UtilClient.is_unset(request.solution_code):
            body['solutionCode'] = request.solution_code
        if not UtilClient.is_unset(request.user_ids):
            body['userIds'] = request.user_ids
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
            action='CreateTeam',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.CreateTeamResponse(),
            self.execute(params, req, runtime)
        )

    async def create_team_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.CreateTeamRequest,
        headers: dingtalkdvi__1__0_models.CreateTeamHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.CreateTeamResponse:
        """
        @summary 创建团队
        
        @param request: CreateTeamRequest
        @param headers: CreateTeamHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTeamResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.admin_user_ids):
            body['adminUserIds'] = request.admin_user_ids
        if not UtilClient.is_unset(request.dialect_code):
            body['dialectCode'] = request.dialect_code
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.parent_team_code):
            body['parentTeamCode'] = request.parent_team_code
        if not UtilClient.is_unset(request.scene_codes):
            body['sceneCodes'] = request.scene_codes
        if not UtilClient.is_unset(request.solution_code):
            body['solutionCode'] = request.solution_code
        if not UtilClient.is_unset(request.user_ids):
            body['userIds'] = request.user_ids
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
            action='CreateTeam',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.CreateTeamResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_team(
        self,
        request: dingtalkdvi__1__0_models.CreateTeamRequest,
    ) -> dingtalkdvi__1__0_models.CreateTeamResponse:
        """
        @summary 创建团队
        
        @param request: CreateTeamRequest
        @return: CreateTeamResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.CreateTeamHeaders()
        return self.create_team_with_options(request, headers, runtime)

    async def create_team_async(
        self,
        request: dingtalkdvi__1__0_models.CreateTeamRequest,
    ) -> dingtalkdvi__1__0_models.CreateTeamResponse:
        """
        @summary 创建团队
        
        @param request: CreateTeamRequest
        @return: CreateTeamResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.CreateTeamHeaders()
        return await self.create_team_with_options_async(request, headers, runtime)

    def delete_kanjian_task_with_options(
        self,
        request: dingtalkdvi__1__0_models.DeleteKanjianTaskRequest,
        headers: dingtalkdvi__1__0_models.DeleteKanjianTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.DeleteKanjianTaskResponse:
        """
        @summary 删除看鉴任务
        
        @param request: DeleteKanjianTaskRequest
        @param headers: DeleteKanjianTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteKanjianTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_user_id):
            query['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.task_id):
            query['taskId'] = request.task_id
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
            action='DeleteKanjianTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.DeleteKanjianTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def delete_kanjian_task_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.DeleteKanjianTaskRequest,
        headers: dingtalkdvi__1__0_models.DeleteKanjianTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.DeleteKanjianTaskResponse:
        """
        @summary 删除看鉴任务
        
        @param request: DeleteKanjianTaskRequest
        @param headers: DeleteKanjianTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteKanjianTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_user_id):
            query['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.task_id):
            query['taskId'] = request.task_id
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
            action='DeleteKanjianTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.DeleteKanjianTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def delete_kanjian_task(
        self,
        request: dingtalkdvi__1__0_models.DeleteKanjianTaskRequest,
    ) -> dingtalkdvi__1__0_models.DeleteKanjianTaskResponse:
        """
        @summary 删除看鉴任务
        
        @param request: DeleteKanjianTaskRequest
        @return: DeleteKanjianTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.DeleteKanjianTaskHeaders()
        return self.delete_kanjian_task_with_options(request, headers, runtime)

    async def delete_kanjian_task_async(
        self,
        request: dingtalkdvi__1__0_models.DeleteKanjianTaskRequest,
    ) -> dingtalkdvi__1__0_models.DeleteKanjianTaskResponse:
        """
        @summary 删除看鉴任务
        
        @param request: DeleteKanjianTaskRequest
        @return: DeleteKanjianTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.DeleteKanjianTaskHeaders()
        return await self.delete_kanjian_task_with_options_async(request, headers, runtime)

    def delete_recording_schedule_with_options(
        self,
        task_id: str,
        request: dingtalkdvi__1__0_models.DeleteRecordingScheduleRequest,
        headers: dingtalkdvi__1__0_models.DeleteRecordingScheduleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.DeleteRecordingScheduleResponse:
        """
        @summary 删除录制计划
        
        @param request: DeleteRecordingScheduleRequest
        @param headers: DeleteRecordingScheduleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteRecordingScheduleResponse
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
            action='DeleteRecordingSchedule',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/schedules/{task_id}',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.DeleteRecordingScheduleResponse(),
            self.execute(params, req, runtime)
        )

    async def delete_recording_schedule_with_options_async(
        self,
        task_id: str,
        request: dingtalkdvi__1__0_models.DeleteRecordingScheduleRequest,
        headers: dingtalkdvi__1__0_models.DeleteRecordingScheduleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.DeleteRecordingScheduleResponse:
        """
        @summary 删除录制计划
        
        @param request: DeleteRecordingScheduleRequest
        @param headers: DeleteRecordingScheduleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteRecordingScheduleResponse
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
            action='DeleteRecordingSchedule',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/schedules/{task_id}',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.DeleteRecordingScheduleResponse(),
            await self.execute_async(params, req, runtime)
        )

    def delete_recording_schedule(
        self,
        task_id: str,
        request: dingtalkdvi__1__0_models.DeleteRecordingScheduleRequest,
    ) -> dingtalkdvi__1__0_models.DeleteRecordingScheduleResponse:
        """
        @summary 删除录制计划
        
        @param request: DeleteRecordingScheduleRequest
        @return: DeleteRecordingScheduleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.DeleteRecordingScheduleHeaders()
        return self.delete_recording_schedule_with_options(task_id, request, headers, runtime)

    async def delete_recording_schedule_async(
        self,
        task_id: str,
        request: dingtalkdvi__1__0_models.DeleteRecordingScheduleRequest,
    ) -> dingtalkdvi__1__0_models.DeleteRecordingScheduleResponse:
        """
        @summary 删除录制计划
        
        @param request: DeleteRecordingScheduleRequest
        @return: DeleteRecordingScheduleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.DeleteRecordingScheduleHeaders()
        return await self.delete_recording_schedule_with_options_async(task_id, request, headers, runtime)

    def get_a1device_binding_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetA1DeviceBindingRequest,
        headers: dingtalkdvi__1__0_models.GetA1DeviceBindingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetA1DeviceBindingResponse:
        """
        @summary 获取 A1 系列企业设备当前绑定关系
        
        @param request: GetA1DeviceBindingRequest
        @param headers: GetA1DeviceBindingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetA1DeviceBindingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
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
            action='GetA1DeviceBinding',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/devices/binding/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetA1DeviceBindingResponse(),
            self.execute(params, req, runtime)
        )

    async def get_a1device_binding_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetA1DeviceBindingRequest,
        headers: dingtalkdvi__1__0_models.GetA1DeviceBindingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetA1DeviceBindingResponse:
        """
        @summary 获取 A1 系列企业设备当前绑定关系
        
        @param request: GetA1DeviceBindingRequest
        @param headers: GetA1DeviceBindingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetA1DeviceBindingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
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
            action='GetA1DeviceBinding',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/devices/binding/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetA1DeviceBindingResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_a1device_binding(
        self,
        request: dingtalkdvi__1__0_models.GetA1DeviceBindingRequest,
    ) -> dingtalkdvi__1__0_models.GetA1DeviceBindingResponse:
        """
        @summary 获取 A1 系列企业设备当前绑定关系
        
        @param request: GetA1DeviceBindingRequest
        @return: GetA1DeviceBindingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetA1DeviceBindingHeaders()
        return self.get_a1device_binding_with_options(request, headers, runtime)

    async def get_a1device_binding_async(
        self,
        request: dingtalkdvi__1__0_models.GetA1DeviceBindingRequest,
    ) -> dingtalkdvi__1__0_models.GetA1DeviceBindingResponse:
        """
        @summary 获取 A1 系列企业设备当前绑定关系
        
        @param request: GetA1DeviceBindingRequest
        @return: GetA1DeviceBindingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetA1DeviceBindingHeaders()
        return await self.get_a1device_binding_with_options_async(request, headers, runtime)

    def get_a1device_detail_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetA1DeviceDetailRequest,
        headers: dingtalkdvi__1__0_models.GetA1DeviceDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetA1DeviceDetailResponse:
        """
        @summary 获取 A1 系列企业设备详情
        
        @param request: GetA1DeviceDetailRequest
        @param headers: GetA1DeviceDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetA1DeviceDetailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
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
            action='GetA1DeviceDetail',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/devices/info/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetA1DeviceDetailResponse(),
            self.execute(params, req, runtime)
        )

    async def get_a1device_detail_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetA1DeviceDetailRequest,
        headers: dingtalkdvi__1__0_models.GetA1DeviceDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetA1DeviceDetailResponse:
        """
        @summary 获取 A1 系列企业设备详情
        
        @param request: GetA1DeviceDetailRequest
        @param headers: GetA1DeviceDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetA1DeviceDetailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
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
            action='GetA1DeviceDetail',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/devices/info/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetA1DeviceDetailResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_a1device_detail(
        self,
        request: dingtalkdvi__1__0_models.GetA1DeviceDetailRequest,
    ) -> dingtalkdvi__1__0_models.GetA1DeviceDetailResponse:
        """
        @summary 获取 A1 系列企业设备详情
        
        @param request: GetA1DeviceDetailRequest
        @return: GetA1DeviceDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetA1DeviceDetailHeaders()
        return self.get_a1device_detail_with_options(request, headers, runtime)

    async def get_a1device_detail_async(
        self,
        request: dingtalkdvi__1__0_models.GetA1DeviceDetailRequest,
    ) -> dingtalkdvi__1__0_models.GetA1DeviceDetailResponse:
        """
        @summary 获取 A1 系列企业设备详情
        
        @param request: GetA1DeviceDetailRequest
        @return: GetA1DeviceDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetA1DeviceDetailHeaders()
        return await self.get_a1device_detail_with_options_async(request, headers, runtime)

    def get_asr_transcription_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetAsrTranscriptionRequest,
        headers: dingtalkdvi__1__0_models.GetAsrTranscriptionHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetAsrTranscriptionResponse:
        """
        @summary 查询ASR转写结果
        
        @param request: GetAsrTranscriptionRequest
        @param headers: GetAsrTranscriptionHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAsrTranscriptionResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.task_id):
            query['taskId'] = request.task_id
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
            action='GetAsrTranscription',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/asr/transcriptions',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetAsrTranscriptionResponse(),
            self.execute(params, req, runtime)
        )

    async def get_asr_transcription_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetAsrTranscriptionRequest,
        headers: dingtalkdvi__1__0_models.GetAsrTranscriptionHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetAsrTranscriptionResponse:
        """
        @summary 查询ASR转写结果
        
        @param request: GetAsrTranscriptionRequest
        @param headers: GetAsrTranscriptionHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAsrTranscriptionResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.task_id):
            query['taskId'] = request.task_id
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
            action='GetAsrTranscription',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/asr/transcriptions',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetAsrTranscriptionResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_asr_transcription(
        self,
        request: dingtalkdvi__1__0_models.GetAsrTranscriptionRequest,
    ) -> dingtalkdvi__1__0_models.GetAsrTranscriptionResponse:
        """
        @summary 查询ASR转写结果
        
        @param request: GetAsrTranscriptionRequest
        @return: GetAsrTranscriptionResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetAsrTranscriptionHeaders()
        return self.get_asr_transcription_with_options(request, headers, runtime)

    async def get_asr_transcription_async(
        self,
        request: dingtalkdvi__1__0_models.GetAsrTranscriptionRequest,
    ) -> dingtalkdvi__1__0_models.GetAsrTranscriptionResponse:
        """
        @summary 查询ASR转写结果
        
        @param request: GetAsrTranscriptionRequest
        @return: GetAsrTranscriptionResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetAsrTranscriptionHeaders()
        return await self.get_asr_transcription_with_options_async(request, headers, runtime)

    def get_audio_file_download_info_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetAudioFileDownloadInfoRequest,
        headers: dingtalkdvi__1__0_models.GetAudioFileDownloadInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetAudioFileDownloadInfoResponse:
        """
        @summary 获取音频文件下载地址
        
        @param request: GetAudioFileDownloadInfoRequest
        @param headers: GetAudioFileDownloadInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAudioFileDownloadInfoResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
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
            action='GetAudioFileDownloadInfo',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/audio/download',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetAudioFileDownloadInfoResponse(),
            self.execute(params, req, runtime)
        )

    async def get_audio_file_download_info_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetAudioFileDownloadInfoRequest,
        headers: dingtalkdvi__1__0_models.GetAudioFileDownloadInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetAudioFileDownloadInfoResponse:
        """
        @summary 获取音频文件下载地址
        
        @param request: GetAudioFileDownloadInfoRequest
        @param headers: GetAudioFileDownloadInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAudioFileDownloadInfoResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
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
            action='GetAudioFileDownloadInfo',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/audio/download',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetAudioFileDownloadInfoResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_audio_file_download_info(
        self,
        request: dingtalkdvi__1__0_models.GetAudioFileDownloadInfoRequest,
    ) -> dingtalkdvi__1__0_models.GetAudioFileDownloadInfoResponse:
        """
        @summary 获取音频文件下载地址
        
        @param request: GetAudioFileDownloadInfoRequest
        @return: GetAudioFileDownloadInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetAudioFileDownloadInfoHeaders()
        return self.get_audio_file_download_info_with_options(request, headers, runtime)

    async def get_audio_file_download_info_async(
        self,
        request: dingtalkdvi__1__0_models.GetAudioFileDownloadInfoRequest,
    ) -> dingtalkdvi__1__0_models.GetAudioFileDownloadInfoResponse:
        """
        @summary 获取音频文件下载地址
        
        @param request: GetAudioFileDownloadInfoRequest
        @return: GetAudioFileDownloadInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetAudioFileDownloadInfoHeaders()
        return await self.get_audio_file_download_info_with_options_async(request, headers, runtime)

    def get_audio_file_info_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetAudioFileInfoRequest,
        headers: dingtalkdvi__1__0_models.GetAudioFileInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetAudioFileInfoResponse:
        """
        @summary 获取音频文件信息
        
        @param request: GetAudioFileInfoRequest
        @param headers: GetAudioFileInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAudioFileInfoResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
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
            action='GetAudioFileInfo',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/audio/get',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetAudioFileInfoResponse(),
            self.execute(params, req, runtime)
        )

    async def get_audio_file_info_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetAudioFileInfoRequest,
        headers: dingtalkdvi__1__0_models.GetAudioFileInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetAudioFileInfoResponse:
        """
        @summary 获取音频文件信息
        
        @param request: GetAudioFileInfoRequest
        @param headers: GetAudioFileInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAudioFileInfoResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.file_id):
            body['fileId'] = request.file_id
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
            action='GetAudioFileInfo',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/audio/get',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetAudioFileInfoResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_audio_file_info(
        self,
        request: dingtalkdvi__1__0_models.GetAudioFileInfoRequest,
    ) -> dingtalkdvi__1__0_models.GetAudioFileInfoResponse:
        """
        @summary 获取音频文件信息
        
        @param request: GetAudioFileInfoRequest
        @return: GetAudioFileInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetAudioFileInfoHeaders()
        return self.get_audio_file_info_with_options(request, headers, runtime)

    async def get_audio_file_info_async(
        self,
        request: dingtalkdvi__1__0_models.GetAudioFileInfoRequest,
    ) -> dingtalkdvi__1__0_models.GetAudioFileInfoResponse:
        """
        @summary 获取音频文件信息
        
        @param request: GetAudioFileInfoRequest
        @return: GetAudioFileInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetAudioFileInfoHeaders()
        return await self.get_audio_file_info_with_options_async(request, headers, runtime)

    def get_audio_transcript_with_options(
        self,
        file_id: str,
        request: dingtalkdvi__1__0_models.GetAudioTranscriptRequest,
        headers: dingtalkdvi__1__0_models.GetAudioTranscriptHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetAudioTranscriptResponse:
        """
        @summary 获取音频转写信息
        
        @param request: GetAudioTranscriptRequest
        @param headers: GetAudioTranscriptHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAudioTranscriptResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='GetAudioTranscript',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/audio/raw/files/{file_id}/transcripts',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetAudioTranscriptResponse(),
            self.execute(params, req, runtime)
        )

    async def get_audio_transcript_with_options_async(
        self,
        file_id: str,
        request: dingtalkdvi__1__0_models.GetAudioTranscriptRequest,
        headers: dingtalkdvi__1__0_models.GetAudioTranscriptHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetAudioTranscriptResponse:
        """
        @summary 获取音频转写信息
        
        @param request: GetAudioTranscriptRequest
        @param headers: GetAudioTranscriptHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetAudioTranscriptResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='GetAudioTranscript',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/audio/raw/files/{file_id}/transcripts',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetAudioTranscriptResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_audio_transcript(
        self,
        file_id: str,
        request: dingtalkdvi__1__0_models.GetAudioTranscriptRequest,
    ) -> dingtalkdvi__1__0_models.GetAudioTranscriptResponse:
        """
        @summary 获取音频转写信息
        
        @param request: GetAudioTranscriptRequest
        @return: GetAudioTranscriptResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetAudioTranscriptHeaders()
        return self.get_audio_transcript_with_options(file_id, request, headers, runtime)

    async def get_audio_transcript_async(
        self,
        file_id: str,
        request: dingtalkdvi__1__0_models.GetAudioTranscriptRequest,
    ) -> dingtalkdvi__1__0_models.GetAudioTranscriptResponse:
        """
        @summary 获取音频转写信息
        
        @param request: GetAudioTranscriptRequest
        @return: GetAudioTranscriptResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetAudioTranscriptHeaders()
        return await self.get_audio_transcript_with_options_async(file_id, request, headers, runtime)

    def get_customer_info_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetCustomerInfoRequest,
        headers: dingtalkdvi__1__0_models.GetCustomerInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetCustomerInfoResponse:
        """
        @summary 查询客户数据
        
        @param request: GetCustomerInfoRequest
        @param headers: GetCustomerInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetCustomerInfoResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.customer_id):
            query['customerId'] = request.customer_id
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
            action='GetCustomerInfo',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/customer',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetCustomerInfoResponse(),
            self.execute(params, req, runtime)
        )

    async def get_customer_info_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetCustomerInfoRequest,
        headers: dingtalkdvi__1__0_models.GetCustomerInfoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetCustomerInfoResponse:
        """
        @summary 查询客户数据
        
        @param request: GetCustomerInfoRequest
        @param headers: GetCustomerInfoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetCustomerInfoResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.customer_id):
            query['customerId'] = request.customer_id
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
            action='GetCustomerInfo',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/customer',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetCustomerInfoResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_customer_info(
        self,
        request: dingtalkdvi__1__0_models.GetCustomerInfoRequest,
    ) -> dingtalkdvi__1__0_models.GetCustomerInfoResponse:
        """
        @summary 查询客户数据
        
        @param request: GetCustomerInfoRequest
        @return: GetCustomerInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetCustomerInfoHeaders()
        return self.get_customer_info_with_options(request, headers, runtime)

    async def get_customer_info_async(
        self,
        request: dingtalkdvi__1__0_models.GetCustomerInfoRequest,
    ) -> dingtalkdvi__1__0_models.GetCustomerInfoResponse:
        """
        @summary 查询客户数据
        
        @param request: GetCustomerInfoRequest
        @return: GetCustomerInfoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetCustomerInfoHeaders()
        return await self.get_customer_info_with_options_async(request, headers, runtime)

    def get_customer_insight_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetCustomerInsightRequest,
        headers: dingtalkdvi__1__0_models.GetCustomerInsightHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetCustomerInsightResponse:
        """
        @summary 获取客户洞察信息
        
        @param request: GetCustomerInsightRequest
        @param headers: GetCustomerInsightHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetCustomerInsightResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.customer_id):
            query['customerId'] = request.customer_id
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
            action='GetCustomerInsight',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/customers/insights',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetCustomerInsightResponse(),
            self.execute(params, req, runtime)
        )

    async def get_customer_insight_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetCustomerInsightRequest,
        headers: dingtalkdvi__1__0_models.GetCustomerInsightHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetCustomerInsightResponse:
        """
        @summary 获取客户洞察信息
        
        @param request: GetCustomerInsightRequest
        @param headers: GetCustomerInsightHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetCustomerInsightResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.customer_id):
            query['customerId'] = request.customer_id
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
            action='GetCustomerInsight',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/customers/insights',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetCustomerInsightResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_customer_insight(
        self,
        request: dingtalkdvi__1__0_models.GetCustomerInsightRequest,
    ) -> dingtalkdvi__1__0_models.GetCustomerInsightResponse:
        """
        @summary 获取客户洞察信息
        
        @param request: GetCustomerInsightRequest
        @return: GetCustomerInsightResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetCustomerInsightHeaders()
        return self.get_customer_insight_with_options(request, headers, runtime)

    async def get_customer_insight_async(
        self,
        request: dingtalkdvi__1__0_models.GetCustomerInsightRequest,
    ) -> dingtalkdvi__1__0_models.GetCustomerInsightResponse:
        """
        @summary 获取客户洞察信息
        
        @param request: GetCustomerInsightRequest
        @return: GetCustomerInsightResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetCustomerInsightHeaders()
        return await self.get_customer_insight_with_options_async(request, headers, runtime)

    def get_kanjian_device_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianDeviceRequest,
        headers: dingtalkdvi__1__0_models.GetKanjianDeviceHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetKanjianDeviceResponse:
        """
        @summary 查询企业看鉴 BV 设备详情
        
        @param request: GetKanjianDeviceRequest
        @param headers: GetKanjianDeviceHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetKanjianDeviceResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.device_sn):
            query['deviceSn'] = request.device_sn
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
            action='GetKanjianDevice',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/devices/detail',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetKanjianDeviceResponse(),
            self.execute(params, req, runtime)
        )

    async def get_kanjian_device_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianDeviceRequest,
        headers: dingtalkdvi__1__0_models.GetKanjianDeviceHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetKanjianDeviceResponse:
        """
        @summary 查询企业看鉴 BV 设备详情
        
        @param request: GetKanjianDeviceRequest
        @param headers: GetKanjianDeviceHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetKanjianDeviceResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.device_sn):
            query['deviceSn'] = request.device_sn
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
            action='GetKanjianDevice',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/devices/detail',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetKanjianDeviceResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_kanjian_device(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianDeviceRequest,
    ) -> dingtalkdvi__1__0_models.GetKanjianDeviceResponse:
        """
        @summary 查询企业看鉴 BV 设备详情
        
        @param request: GetKanjianDeviceRequest
        @return: GetKanjianDeviceResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetKanjianDeviceHeaders()
        return self.get_kanjian_device_with_options(request, headers, runtime)

    async def get_kanjian_device_async(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianDeviceRequest,
    ) -> dingtalkdvi__1__0_models.GetKanjianDeviceResponse:
        """
        @summary 查询企业看鉴 BV 设备详情
        
        @param request: GetKanjianDeviceRequest
        @return: GetKanjianDeviceResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetKanjianDeviceHeaders()
        return await self.get_kanjian_device_with_options_async(request, headers, runtime)

    def get_kanjian_record_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianRecordRequest,
        headers: dingtalkdvi__1__0_models.GetKanjianRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetKanjianRecordResponse:
        """
        @summary 查询看鉴记录详情
        
        @param request: GetKanjianRecordRequest
        @param headers: GetKanjianRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetKanjianRecordResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='GetKanjianRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/detail',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetKanjianRecordResponse(),
            self.execute(params, req, runtime)
        )

    async def get_kanjian_record_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianRecordRequest,
        headers: dingtalkdvi__1__0_models.GetKanjianRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetKanjianRecordResponse:
        """
        @summary 查询看鉴记录详情
        
        @param request: GetKanjianRecordRequest
        @param headers: GetKanjianRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetKanjianRecordResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='GetKanjianRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/detail',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetKanjianRecordResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_kanjian_record(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianRecordRequest,
    ) -> dingtalkdvi__1__0_models.GetKanjianRecordResponse:
        """
        @summary 查询看鉴记录详情
        
        @param request: GetKanjianRecordRequest
        @return: GetKanjianRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetKanjianRecordHeaders()
        return self.get_kanjian_record_with_options(request, headers, runtime)

    async def get_kanjian_record_async(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianRecordRequest,
    ) -> dingtalkdvi__1__0_models.GetKanjianRecordResponse:
        """
        @summary 查询看鉴记录详情
        
        @param request: GetKanjianRecordRequest
        @return: GetKanjianRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetKanjianRecordHeaders()
        return await self.get_kanjian_record_with_options_async(request, headers, runtime)

    def get_kanjian_task_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianTaskRequest,
        headers: dingtalkdvi__1__0_models.GetKanjianTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetKanjianTaskResponse:
        """
        @summary 查询看鉴主任务详情及子任务列表
        
        @param request: GetKanjianTaskRequest
        @param headers: GetKanjianTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetKanjianTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.task_id):
            query['taskId'] = request.task_id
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
            action='GetKanjianTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks/detail',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetKanjianTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def get_kanjian_task_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianTaskRequest,
        headers: dingtalkdvi__1__0_models.GetKanjianTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetKanjianTaskResponse:
        """
        @summary 查询看鉴主任务详情及子任务列表
        
        @param request: GetKanjianTaskRequest
        @param headers: GetKanjianTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetKanjianTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.task_id):
            query['taskId'] = request.task_id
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
            action='GetKanjianTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks/detail',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetKanjianTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_kanjian_task(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianTaskRequest,
    ) -> dingtalkdvi__1__0_models.GetKanjianTaskResponse:
        """
        @summary 查询看鉴主任务详情及子任务列表
        
        @param request: GetKanjianTaskRequest
        @return: GetKanjianTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetKanjianTaskHeaders()
        return self.get_kanjian_task_with_options(request, headers, runtime)

    async def get_kanjian_task_async(
        self,
        request: dingtalkdvi__1__0_models.GetKanjianTaskRequest,
    ) -> dingtalkdvi__1__0_models.GetKanjianTaskResponse:
        """
        @summary 查询看鉴主任务详情及子任务列表
        
        @param request: GetKanjianTaskRequest
        @return: GetKanjianTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetKanjianTaskHeaders()
        return await self.get_kanjian_task_with_options_async(request, headers, runtime)

    def get_recording_schedule_with_options(
        self,
        task_id: str,
        request: dingtalkdvi__1__0_models.GetRecordingScheduleRequest,
        headers: dingtalkdvi__1__0_models.GetRecordingScheduleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetRecordingScheduleResponse:
        """
        @summary 获取录制计划
        
        @param request: GetRecordingScheduleRequest
        @param headers: GetRecordingScheduleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetRecordingScheduleResponse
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
            action='GetRecordingSchedule',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/schedules/{task_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetRecordingScheduleResponse(),
            self.execute(params, req, runtime)
        )

    async def get_recording_schedule_with_options_async(
        self,
        task_id: str,
        request: dingtalkdvi__1__0_models.GetRecordingScheduleRequest,
        headers: dingtalkdvi__1__0_models.GetRecordingScheduleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetRecordingScheduleResponse:
        """
        @summary 获取录制计划
        
        @param request: GetRecordingScheduleRequest
        @param headers: GetRecordingScheduleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetRecordingScheduleResponse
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
            action='GetRecordingSchedule',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/schedules/{task_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetRecordingScheduleResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_recording_schedule(
        self,
        task_id: str,
        request: dingtalkdvi__1__0_models.GetRecordingScheduleRequest,
    ) -> dingtalkdvi__1__0_models.GetRecordingScheduleResponse:
        """
        @summary 获取录制计划
        
        @param request: GetRecordingScheduleRequest
        @return: GetRecordingScheduleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetRecordingScheduleHeaders()
        return self.get_recording_schedule_with_options(task_id, request, headers, runtime)

    async def get_recording_schedule_async(
        self,
        task_id: str,
        request: dingtalkdvi__1__0_models.GetRecordingScheduleRequest,
    ) -> dingtalkdvi__1__0_models.GetRecordingScheduleResponse:
        """
        @summary 获取录制计划
        
        @param request: GetRecordingScheduleRequest
        @return: GetRecordingScheduleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetRecordingScheduleHeaders()
        return await self.get_recording_schedule_with_options_async(task_id, request, headers, runtime)

    def get_service_chapter_summary_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetServiceChapterSummaryRequest,
        headers: dingtalkdvi__1__0_models.GetServiceChapterSummaryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceChapterSummaryResponse:
        """
        @summary 获取服务章节摘要
        
        @param request: GetServiceChapterSummaryRequest
        @param headers: GetServiceChapterSummaryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceChapterSummaryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='GetServiceChapterSummary',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/chapters/summary',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceChapterSummaryResponse(),
            self.execute(params, req, runtime)
        )

    async def get_service_chapter_summary_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceChapterSummaryRequest,
        headers: dingtalkdvi__1__0_models.GetServiceChapterSummaryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceChapterSummaryResponse:
        """
        @summary 获取服务章节摘要
        
        @param request: GetServiceChapterSummaryRequest
        @param headers: GetServiceChapterSummaryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceChapterSummaryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='GetServiceChapterSummary',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/chapters/summary',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceChapterSummaryResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_service_chapter_summary(
        self,
        request: dingtalkdvi__1__0_models.GetServiceChapterSummaryRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceChapterSummaryResponse:
        """
        @summary 获取服务章节摘要
        
        @param request: GetServiceChapterSummaryRequest
        @return: GetServiceChapterSummaryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceChapterSummaryHeaders()
        return self.get_service_chapter_summary_with_options(request, headers, runtime)

    async def get_service_chapter_summary_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceChapterSummaryRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceChapterSummaryResponse:
        """
        @summary 获取服务章节摘要
        
        @param request: GetServiceChapterSummaryRequest
        @return: GetServiceChapterSummaryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceChapterSummaryHeaders()
        return await self.get_service_chapter_summary_with_options_async(request, headers, runtime)

    def get_service_chat_summary_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetServiceChatSummaryRequest,
        headers: dingtalkdvi__1__0_models.GetServiceChatSummaryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceChatSummaryResponse:
        """
        @summary 获取服务会话总结
        
        @param request: GetServiceChatSummaryRequest
        @param headers: GetServiceChatSummaryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceChatSummaryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='GetServiceChatSummary',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/chats/summary',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceChatSummaryResponse(),
            self.execute(params, req, runtime)
        )

    async def get_service_chat_summary_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceChatSummaryRequest,
        headers: dingtalkdvi__1__0_models.GetServiceChatSummaryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceChatSummaryResponse:
        """
        @summary 获取服务会话总结
        
        @param request: GetServiceChatSummaryRequest
        @param headers: GetServiceChatSummaryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceChatSummaryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='GetServiceChatSummary',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/chats/summary',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceChatSummaryResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_service_chat_summary(
        self,
        request: dingtalkdvi__1__0_models.GetServiceChatSummaryRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceChatSummaryResponse:
        """
        @summary 获取服务会话总结
        
        @param request: GetServiceChatSummaryRequest
        @return: GetServiceChatSummaryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceChatSummaryHeaders()
        return self.get_service_chat_summary_with_options(request, headers, runtime)

    async def get_service_chat_summary_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceChatSummaryRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceChatSummaryResponse:
        """
        @summary 获取服务会话总结
        
        @param request: GetServiceChatSummaryRequest
        @return: GetServiceChatSummaryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceChatSummaryHeaders()
        return await self.get_service_chat_summary_with_options_async(request, headers, runtime)

    def get_service_quality_inspection_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetServiceQualityInspectionRequest,
        headers: dingtalkdvi__1__0_models.GetServiceQualityInspectionHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceQualityInspectionResponse:
        """
        @summary 查询服务质检信息
        
        @param request: GetServiceQualityInspectionRequest
        @param headers: GetServiceQualityInspectionHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceQualityInspectionResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='GetServiceQualityInspection',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/quality-inspections',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceQualityInspectionResponse(),
            self.execute(params, req, runtime)
        )

    async def get_service_quality_inspection_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceQualityInspectionRequest,
        headers: dingtalkdvi__1__0_models.GetServiceQualityInspectionHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceQualityInspectionResponse:
        """
        @summary 查询服务质检信息
        
        @param request: GetServiceQualityInspectionRequest
        @param headers: GetServiceQualityInspectionHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceQualityInspectionResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='GetServiceQualityInspection',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/quality-inspections',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceQualityInspectionResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_service_quality_inspection(
        self,
        request: dingtalkdvi__1__0_models.GetServiceQualityInspectionRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceQualityInspectionResponse:
        """
        @summary 查询服务质检信息
        
        @param request: GetServiceQualityInspectionRequest
        @return: GetServiceQualityInspectionResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceQualityInspectionHeaders()
        return self.get_service_quality_inspection_with_options(request, headers, runtime)

    async def get_service_quality_inspection_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceQualityInspectionRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceQualityInspectionResponse:
        """
        @summary 查询服务质检信息
        
        @param request: GetServiceQualityInspectionRequest
        @return: GetServiceQualityInspectionResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceQualityInspectionHeaders()
        return await self.get_service_quality_inspection_with_options_async(request, headers, runtime)

    def get_service_record_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetServiceRecordRequest,
        headers: dingtalkdvi__1__0_models.GetServiceRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceRecordResponse:
        """
        @summary 获取单条服务记录
        
        @param request: GetServiceRecordRequest
        @param headers: GetServiceRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceRecordResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.id):
            query['id'] = request.id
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
            action='GetServiceRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-record',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceRecordResponse(),
            self.execute(params, req, runtime)
        )

    async def get_service_record_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceRecordRequest,
        headers: dingtalkdvi__1__0_models.GetServiceRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceRecordResponse:
        """
        @summary 获取单条服务记录
        
        @param request: GetServiceRecordRequest
        @param headers: GetServiceRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceRecordResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.id):
            query['id'] = request.id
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
            action='GetServiceRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-record',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceRecordResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_service_record(
        self,
        request: dingtalkdvi__1__0_models.GetServiceRecordRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceRecordResponse:
        """
        @summary 获取单条服务记录
        
        @param request: GetServiceRecordRequest
        @return: GetServiceRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceRecordHeaders()
        return self.get_service_record_with_options(request, headers, runtime)

    async def get_service_record_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceRecordRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceRecordResponse:
        """
        @summary 获取单条服务记录
        
        @param request: GetServiceRecordRequest
        @return: GetServiceRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceRecordHeaders()
        return await self.get_service_record_with_options_async(request, headers, runtime)

    def get_service_record_transcript_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetServiceRecordTranscriptRequest,
        headers: dingtalkdvi__1__0_models.GetServiceRecordTranscriptHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceRecordTranscriptResponse:
        """
        @summary 获取服务记录音频转写信息
        
        @param request: GetServiceRecordTranscriptRequest
        @param headers: GetServiceRecordTranscriptHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceRecordTranscriptResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.id):
            query['id'] = request.id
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
            action='GetServiceRecordTranscript',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/transcript',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceRecordTranscriptResponse(),
            self.execute(params, req, runtime)
        )

    async def get_service_record_transcript_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceRecordTranscriptRequest,
        headers: dingtalkdvi__1__0_models.GetServiceRecordTranscriptHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetServiceRecordTranscriptResponse:
        """
        @summary 获取服务记录音频转写信息
        
        @param request: GetServiceRecordTranscriptRequest
        @param headers: GetServiceRecordTranscriptHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetServiceRecordTranscriptResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.id):
            query['id'] = request.id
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
            action='GetServiceRecordTranscript',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/transcript',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetServiceRecordTranscriptResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_service_record_transcript(
        self,
        request: dingtalkdvi__1__0_models.GetServiceRecordTranscriptRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceRecordTranscriptResponse:
        """
        @summary 获取服务记录音频转写信息
        
        @param request: GetServiceRecordTranscriptRequest
        @return: GetServiceRecordTranscriptResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceRecordTranscriptHeaders()
        return self.get_service_record_transcript_with_options(request, headers, runtime)

    async def get_service_record_transcript_async(
        self,
        request: dingtalkdvi__1__0_models.GetServiceRecordTranscriptRequest,
    ) -> dingtalkdvi__1__0_models.GetServiceRecordTranscriptResponse:
        """
        @summary 获取服务记录音频转写信息
        
        @param request: GetServiceRecordTranscriptRequest
        @return: GetServiceRecordTranscriptResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetServiceRecordTranscriptHeaders()
        return await self.get_service_record_transcript_with_options_async(request, headers, runtime)

    def get_solution_config_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetSolutionConfigRequest,
        headers: dingtalkdvi__1__0_models.GetSolutionConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetSolutionConfigResponse:
        """
        @summary 获取分析方案配置
        
        @param request: GetSolutionConfigRequest
        @param headers: GetSolutionConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetSolutionConfigResponse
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
            action='GetSolutionConfig',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/solutions/configurations',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetSolutionConfigResponse(),
            self.execute(params, req, runtime)
        )

    async def get_solution_config_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetSolutionConfigRequest,
        headers: dingtalkdvi__1__0_models.GetSolutionConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetSolutionConfigResponse:
        """
        @summary 获取分析方案配置
        
        @param request: GetSolutionConfigRequest
        @param headers: GetSolutionConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetSolutionConfigResponse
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
            action='GetSolutionConfig',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/solutions/configurations',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetSolutionConfigResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_solution_config(
        self,
        request: dingtalkdvi__1__0_models.GetSolutionConfigRequest,
    ) -> dingtalkdvi__1__0_models.GetSolutionConfigResponse:
        """
        @summary 获取分析方案配置
        
        @param request: GetSolutionConfigRequest
        @return: GetSolutionConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetSolutionConfigHeaders()
        return self.get_solution_config_with_options(request, headers, runtime)

    async def get_solution_config_async(
        self,
        request: dingtalkdvi__1__0_models.GetSolutionConfigRequest,
    ) -> dingtalkdvi__1__0_models.GetSolutionConfigResponse:
        """
        @summary 获取分析方案配置
        
        @param request: GetSolutionConfigRequest
        @return: GetSolutionConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetSolutionConfigHeaders()
        return await self.get_solution_config_with_options_async(request, headers, runtime)

    def get_team_with_options(
        self,
        team_code: str,
        request: dingtalkdvi__1__0_models.GetTeamRequest,
        headers: dingtalkdvi__1__0_models.GetTeamHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetTeamResponse:
        """
        @summary 获取团队信息
        
        @param request: GetTeamRequest
        @param headers: GetTeamHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTeamResponse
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
            action='GetTeam',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams/{team_code}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetTeamResponse(),
            self.execute(params, req, runtime)
        )

    async def get_team_with_options_async(
        self,
        team_code: str,
        request: dingtalkdvi__1__0_models.GetTeamRequest,
        headers: dingtalkdvi__1__0_models.GetTeamHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetTeamResponse:
        """
        @summary 获取团队信息
        
        @param request: GetTeamRequest
        @param headers: GetTeamHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTeamResponse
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
            action='GetTeam',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams/{team_code}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetTeamResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_team(
        self,
        team_code: str,
        request: dingtalkdvi__1__0_models.GetTeamRequest,
    ) -> dingtalkdvi__1__0_models.GetTeamResponse:
        """
        @summary 获取团队信息
        
        @param request: GetTeamRequest
        @return: GetTeamResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetTeamHeaders()
        return self.get_team_with_options(team_code, request, headers, runtime)

    async def get_team_async(
        self,
        team_code: str,
        request: dingtalkdvi__1__0_models.GetTeamRequest,
    ) -> dingtalkdvi__1__0_models.GetTeamResponse:
        """
        @summary 获取团队信息
        
        @param request: GetTeamRequest
        @return: GetTeamResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetTeamHeaders()
        return await self.get_team_with_options_async(team_code, request, headers, runtime)

    def get_team_member_with_options(
        self,
        team_code: str,
        request: dingtalkdvi__1__0_models.GetTeamMemberRequest,
        headers: dingtalkdvi__1__0_models.GetTeamMemberHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetTeamMemberResponse:
        """
        @summary 查询团队成员
        
        @param request: GetTeamMemberRequest
        @param headers: GetTeamMemberHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTeamMemberResponse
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
            action='GetTeamMember',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams/{team_code}/members',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetTeamMemberResponse(),
            self.execute(params, req, runtime)
        )

    async def get_team_member_with_options_async(
        self,
        team_code: str,
        request: dingtalkdvi__1__0_models.GetTeamMemberRequest,
        headers: dingtalkdvi__1__0_models.GetTeamMemberHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetTeamMemberResponse:
        """
        @summary 查询团队成员
        
        @param request: GetTeamMemberRequest
        @param headers: GetTeamMemberHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTeamMemberResponse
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
            action='GetTeamMember',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams/{team_code}/members',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetTeamMemberResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_team_member(
        self,
        team_code: str,
        request: dingtalkdvi__1__0_models.GetTeamMemberRequest,
    ) -> dingtalkdvi__1__0_models.GetTeamMemberResponse:
        """
        @summary 查询团队成员
        
        @param request: GetTeamMemberRequest
        @return: GetTeamMemberResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetTeamMemberHeaders()
        return self.get_team_member_with_options(team_code, request, headers, runtime)

    async def get_team_member_async(
        self,
        team_code: str,
        request: dingtalkdvi__1__0_models.GetTeamMemberRequest,
    ) -> dingtalkdvi__1__0_models.GetTeamMemberResponse:
        """
        @summary 查询团队成员
        
        @param request: GetTeamMemberRequest
        @return: GetTeamMemberResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetTeamMemberHeaders()
        return await self.get_team_member_with_options_async(team_code, request, headers, runtime)

    def get_transcript_summary_with_options(
        self,
        request: dingtalkdvi__1__0_models.GetTranscriptSummaryRequest,
        headers: dingtalkdvi__1__0_models.GetTranscriptSummaryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetTranscriptSummaryResponse:
        """
        @summary 获取文件转写的概要信息
        
        @param request: GetTranscriptSummaryRequest
        @param headers: GetTranscriptSummaryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTranscriptSummaryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.device_type):
            query['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.file_id):
            query['fileId'] = request.file_id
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
            action='GetTranscriptSummary',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/transcripts/summary',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetTranscriptSummaryResponse(),
            self.execute(params, req, runtime)
        )

    async def get_transcript_summary_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.GetTranscriptSummaryRequest,
        headers: dingtalkdvi__1__0_models.GetTranscriptSummaryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.GetTranscriptSummaryResponse:
        """
        @summary 获取文件转写的概要信息
        
        @param request: GetTranscriptSummaryRequest
        @param headers: GetTranscriptSummaryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTranscriptSummaryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.device_type):
            query['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.file_id):
            query['fileId'] = request.file_id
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
            action='GetTranscriptSummary',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/transcripts/summary',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.GetTranscriptSummaryResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_transcript_summary(
        self,
        request: dingtalkdvi__1__0_models.GetTranscriptSummaryRequest,
    ) -> dingtalkdvi__1__0_models.GetTranscriptSummaryResponse:
        """
        @summary 获取文件转写的概要信息
        
        @param request: GetTranscriptSummaryRequest
        @return: GetTranscriptSummaryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetTranscriptSummaryHeaders()
        return self.get_transcript_summary_with_options(request, headers, runtime)

    async def get_transcript_summary_async(
        self,
        request: dingtalkdvi__1__0_models.GetTranscriptSummaryRequest,
    ) -> dingtalkdvi__1__0_models.GetTranscriptSummaryResponse:
        """
        @summary 获取文件转写的概要信息
        
        @param request: GetTranscriptSummaryRequest
        @return: GetTranscriptSummaryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.GetTranscriptSummaryHeaders()
        return await self.get_transcript_summary_with_options_async(request, headers, runtime)

    def list_a1device_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListA1DeviceRequest,
        headers: dingtalkdvi__1__0_models.ListA1DeviceHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListA1DeviceResponse:
        """
        @summary 分页查询 A1 系列企业设备列表
        
        @param request: ListA1DeviceRequest
        @param headers: ListA1DeviceHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListA1DeviceResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.max_results):
            body['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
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
            action='ListA1Device',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/devices/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListA1DeviceResponse(),
            self.execute(params, req, runtime)
        )

    async def list_a1device_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListA1DeviceRequest,
        headers: dingtalkdvi__1__0_models.ListA1DeviceHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListA1DeviceResponse:
        """
        @summary 分页查询 A1 系列企业设备列表
        
        @param request: ListA1DeviceRequest
        @param headers: ListA1DeviceHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListA1DeviceResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.max_results):
            body['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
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
            action='ListA1Device',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/devices/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListA1DeviceResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_a1device(
        self,
        request: dingtalkdvi__1__0_models.ListA1DeviceRequest,
    ) -> dingtalkdvi__1__0_models.ListA1DeviceResponse:
        """
        @summary 分页查询 A1 系列企业设备列表
        
        @param request: ListA1DeviceRequest
        @return: ListA1DeviceResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListA1DeviceHeaders()
        return self.list_a1device_with_options(request, headers, runtime)

    async def list_a1device_async(
        self,
        request: dingtalkdvi__1__0_models.ListA1DeviceRequest,
    ) -> dingtalkdvi__1__0_models.ListA1DeviceResponse:
        """
        @summary 分页查询 A1 系列企业设备列表
        
        @param request: ListA1DeviceRequest
        @return: ListA1DeviceResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListA1DeviceHeaders()
        return await self.list_a1device_with_options_async(request, headers, runtime)

    def list_a1industry_user_devices_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListA1IndustryUserDevicesRequest,
        headers: dingtalkdvi__1__0_models.ListA1IndustryUserDevicesHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListA1IndustryUserDevicesResponse:
        """
        @summary 查询指定绑定人在授权企业中的 A1、A2 企业版设备
        
        @param request: ListA1IndustryUserDevicesRequest
        @param headers: ListA1IndustryUserDevicesHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListA1IndustryUserDevicesResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.max_results):
            body['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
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
            action='ListA1IndustryUserDevices',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/industry/users/devices/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListA1IndustryUserDevicesResponse(),
            self.execute(params, req, runtime)
        )

    async def list_a1industry_user_devices_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListA1IndustryUserDevicesRequest,
        headers: dingtalkdvi__1__0_models.ListA1IndustryUserDevicesHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListA1IndustryUserDevicesResponse:
        """
        @summary 查询指定绑定人在授权企业中的 A1、A2 企业版设备
        
        @param request: ListA1IndustryUserDevicesRequest
        @param headers: ListA1IndustryUserDevicesHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListA1IndustryUserDevicesResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.max_results):
            body['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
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
            action='ListA1IndustryUserDevices',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/a1/industry/users/devices/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListA1IndustryUserDevicesResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_a1industry_user_devices(
        self,
        request: dingtalkdvi__1__0_models.ListA1IndustryUserDevicesRequest,
    ) -> dingtalkdvi__1__0_models.ListA1IndustryUserDevicesResponse:
        """
        @summary 查询指定绑定人在授权企业中的 A1、A2 企业版设备
        
        @param request: ListA1IndustryUserDevicesRequest
        @return: ListA1IndustryUserDevicesResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListA1IndustryUserDevicesHeaders()
        return self.list_a1industry_user_devices_with_options(request, headers, runtime)

    async def list_a1industry_user_devices_async(
        self,
        request: dingtalkdvi__1__0_models.ListA1IndustryUserDevicesRequest,
    ) -> dingtalkdvi__1__0_models.ListA1IndustryUserDevicesResponse:
        """
        @summary 查询指定绑定人在授权企业中的 A1、A2 企业版设备
        
        @param request: ListA1IndustryUserDevicesRequest
        @return: ListA1IndustryUserDevicesResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListA1IndustryUserDevicesHeaders()
        return await self.list_a1industry_user_devices_with_options_async(request, headers, runtime)

    def list_customer_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListCustomerRequest,
        headers: dingtalkdvi__1__0_models.ListCustomerHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListCustomerResponse:
        """
        @summary 查询客户列表
        
        @param request: ListCustomerRequest
        @param headers: ListCustomerHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListCustomerResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.owner_user_id):
            query['ownerUserId'] = request.owner_user_id
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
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
            action='ListCustomer',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/customers',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListCustomerResponse(),
            self.execute(params, req, runtime)
        )

    async def list_customer_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListCustomerRequest,
        headers: dingtalkdvi__1__0_models.ListCustomerHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListCustomerResponse:
        """
        @summary 查询客户列表
        
        @param request: ListCustomerRequest
        @param headers: ListCustomerHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListCustomerResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.owner_user_id):
            query['ownerUserId'] = request.owner_user_id
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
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
            action='ListCustomer',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/customers',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListCustomerResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_customer(
        self,
        request: dingtalkdvi__1__0_models.ListCustomerRequest,
    ) -> dingtalkdvi__1__0_models.ListCustomerResponse:
        """
        @summary 查询客户列表
        
        @param request: ListCustomerRequest
        @return: ListCustomerResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListCustomerHeaders()
        return self.list_customer_with_options(request, headers, runtime)

    async def list_customer_async(
        self,
        request: dingtalkdvi__1__0_models.ListCustomerRequest,
    ) -> dingtalkdvi__1__0_models.ListCustomerResponse:
        """
        @summary 查询客户列表
        
        @param request: ListCustomerRequest
        @return: ListCustomerResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListCustomerHeaders()
        return await self.list_customer_with_options_async(request, headers, runtime)

    def list_device_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListDeviceRequest,
        headers: dingtalkdvi__1__0_models.ListDeviceHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListDeviceResponse:
        """
        @summary 分页查询设备列表
        
        @param request: ListDeviceRequest
        @param headers: ListDeviceHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListDeviceResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.sn):
            query['sn'] = request.sn
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='ListDevice',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListDeviceResponse(),
            self.execute(params, req, runtime)
        )

    async def list_device_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListDeviceRequest,
        headers: dingtalkdvi__1__0_models.ListDeviceHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListDeviceResponse:
        """
        @summary 分页查询设备列表
        
        @param request: ListDeviceRequest
        @param headers: ListDeviceHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListDeviceResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.sn):
            query['sn'] = request.sn
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='ListDevice',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListDeviceResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_device(
        self,
        request: dingtalkdvi__1__0_models.ListDeviceRequest,
    ) -> dingtalkdvi__1__0_models.ListDeviceResponse:
        """
        @summary 分页查询设备列表
        
        @param request: ListDeviceRequest
        @return: ListDeviceResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListDeviceHeaders()
        return self.list_device_with_options(request, headers, runtime)

    async def list_device_async(
        self,
        request: dingtalkdvi__1__0_models.ListDeviceRequest,
    ) -> dingtalkdvi__1__0_models.ListDeviceResponse:
        """
        @summary 分页查询设备列表
        
        @param request: ListDeviceRequest
        @return: ListDeviceResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListDeviceHeaders()
        return await self.list_device_with_options_async(request, headers, runtime)

    def list_device_recording_duration_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListDeviceRecordingDurationRequest,
        headers: dingtalkdvi__1__0_models.ListDeviceRecordingDurationHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListDeviceRecordingDurationResponse:
        """
        @summary 分页查询设备录音时长
        
        @param request: ListDeviceRecordingDurationRequest
        @param headers: ListDeviceRecordingDurationHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListDeviceRecordingDurationResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.sn):
            query['sn'] = request.sn
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='ListDeviceRecordingDuration',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording-durations',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListDeviceRecordingDurationResponse(),
            self.execute(params, req, runtime)
        )

    async def list_device_recording_duration_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListDeviceRecordingDurationRequest,
        headers: dingtalkdvi__1__0_models.ListDeviceRecordingDurationHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListDeviceRecordingDurationResponse:
        """
        @summary 分页查询设备录音时长
        
        @param request: ListDeviceRecordingDurationRequest
        @param headers: ListDeviceRecordingDurationHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListDeviceRecordingDurationResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.sn):
            query['sn'] = request.sn
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='ListDeviceRecordingDuration',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording-durations',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListDeviceRecordingDurationResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_device_recording_duration(
        self,
        request: dingtalkdvi__1__0_models.ListDeviceRecordingDurationRequest,
    ) -> dingtalkdvi__1__0_models.ListDeviceRecordingDurationResponse:
        """
        @summary 分页查询设备录音时长
        
        @param request: ListDeviceRecordingDurationRequest
        @return: ListDeviceRecordingDurationResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListDeviceRecordingDurationHeaders()
        return self.list_device_recording_duration_with_options(request, headers, runtime)

    async def list_device_recording_duration_async(
        self,
        request: dingtalkdvi__1__0_models.ListDeviceRecordingDurationRequest,
    ) -> dingtalkdvi__1__0_models.ListDeviceRecordingDurationResponse:
        """
        @summary 分页查询设备录音时长
        
        @param request: ListDeviceRecordingDurationRequest
        @return: ListDeviceRecordingDurationResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListDeviceRecordingDurationHeaders()
        return await self.list_device_recording_duration_with_options_async(request, headers, runtime)

    def list_kanjian_devices_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianDevicesRequest,
        headers: dingtalkdvi__1__0_models.ListKanjianDevicesHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListKanjianDevicesResponse:
        """
        @summary 分页查询看鉴 BV 设备列表
        
        @param request: ListKanjianDevicesRequest
        @param headers: ListKanjianDevicesHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListKanjianDevicesResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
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
            action='ListKanjianDevices',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/devices',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListKanjianDevicesResponse(),
            self.execute(params, req, runtime)
        )

    async def list_kanjian_devices_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianDevicesRequest,
        headers: dingtalkdvi__1__0_models.ListKanjianDevicesHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListKanjianDevicesResponse:
        """
        @summary 分页查询看鉴 BV 设备列表
        
        @param request: ListKanjianDevicesRequest
        @param headers: ListKanjianDevicesHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListKanjianDevicesResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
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
            action='ListKanjianDevices',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/devices',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListKanjianDevicesResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_kanjian_devices(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianDevicesRequest,
    ) -> dingtalkdvi__1__0_models.ListKanjianDevicesResponse:
        """
        @summary 分页查询看鉴 BV 设备列表
        
        @param request: ListKanjianDevicesRequest
        @return: ListKanjianDevicesResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListKanjianDevicesHeaders()
        return self.list_kanjian_devices_with_options(request, headers, runtime)

    async def list_kanjian_devices_async(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianDevicesRequest,
    ) -> dingtalkdvi__1__0_models.ListKanjianDevicesResponse:
        """
        @summary 分页查询看鉴 BV 设备列表
        
        @param request: ListKanjianDevicesRequest
        @return: ListKanjianDevicesResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListKanjianDevicesHeaders()
        return await self.list_kanjian_devices_with_options_async(request, headers, runtime)

    def list_kanjian_records_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianRecordsRequest,
        headers: dingtalkdvi__1__0_models.ListKanjianRecordsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListKanjianRecordsResponse:
        """
        @summary 分页查询看鉴记录列表
        
        @param request: ListKanjianRecordsRequest
        @param headers: ListKanjianRecordsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListKanjianRecordsResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.device_sn):
            query['deviceSn'] = request.device_sn
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.main_task_id):
            query['mainTaskId'] = request.main_task_id
        if not UtilClient.is_unset(request.operator_user_id):
            query['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.source):
            query['source'] = request.source
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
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
            action='ListKanjianRecords',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListKanjianRecordsResponse(),
            self.execute(params, req, runtime)
        )

    async def list_kanjian_records_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianRecordsRequest,
        headers: dingtalkdvi__1__0_models.ListKanjianRecordsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListKanjianRecordsResponse:
        """
        @summary 分页查询看鉴记录列表
        
        @param request: ListKanjianRecordsRequest
        @param headers: ListKanjianRecordsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListKanjianRecordsResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.device_sn):
            query['deviceSn'] = request.device_sn
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.main_task_id):
            query['mainTaskId'] = request.main_task_id
        if not UtilClient.is_unset(request.operator_user_id):
            query['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.source):
            query['source'] = request.source
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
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
            action='ListKanjianRecords',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListKanjianRecordsResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_kanjian_records(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianRecordsRequest,
    ) -> dingtalkdvi__1__0_models.ListKanjianRecordsResponse:
        """
        @summary 分页查询看鉴记录列表
        
        @param request: ListKanjianRecordsRequest
        @return: ListKanjianRecordsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListKanjianRecordsHeaders()
        return self.list_kanjian_records_with_options(request, headers, runtime)

    async def list_kanjian_records_async(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianRecordsRequest,
    ) -> dingtalkdvi__1__0_models.ListKanjianRecordsResponse:
        """
        @summary 分页查询看鉴记录列表
        
        @param request: ListKanjianRecordsRequest
        @return: ListKanjianRecordsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListKanjianRecordsHeaders()
        return await self.list_kanjian_records_with_options_async(request, headers, runtime)

    def list_kanjian_tasks_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianTasksRequest,
        headers: dingtalkdvi__1__0_models.ListKanjianTasksHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListKanjianTasksResponse:
        """
        @summary 分页查询看鉴任务列表
        
        @param request: ListKanjianTasksRequest
        @param headers: ListKanjianTasksHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListKanjianTasksResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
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
            action='ListKanjianTasks',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListKanjianTasksResponse(),
            self.execute(params, req, runtime)
        )

    async def list_kanjian_tasks_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianTasksRequest,
        headers: dingtalkdvi__1__0_models.ListKanjianTasksHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListKanjianTasksResponse:
        """
        @summary 分页查询看鉴任务列表
        
        @param request: ListKanjianTasksRequest
        @param headers: ListKanjianTasksHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListKanjianTasksResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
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
            action='ListKanjianTasks',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListKanjianTasksResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_kanjian_tasks(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianTasksRequest,
    ) -> dingtalkdvi__1__0_models.ListKanjianTasksResponse:
        """
        @summary 分页查询看鉴任务列表
        
        @param request: ListKanjianTasksRequest
        @return: ListKanjianTasksResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListKanjianTasksHeaders()
        return self.list_kanjian_tasks_with_options(request, headers, runtime)

    async def list_kanjian_tasks_async(
        self,
        request: dingtalkdvi__1__0_models.ListKanjianTasksRequest,
    ) -> dingtalkdvi__1__0_models.ListKanjianTasksResponse:
        """
        @summary 分页查询看鉴任务列表
        
        @param request: ListKanjianTasksRequest
        @return: ListKanjianTasksResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListKanjianTasksHeaders()
        return await self.list_kanjian_tasks_with_options_async(request, headers, runtime)

    def list_service_record_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListServiceRecordRequest,
        headers: dingtalkdvi__1__0_models.ListServiceRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListServiceRecordResponse:
        """
        @summary 分页查询服务记录
        
        @param request: ListServiceRecordRequest
        @param headers: ListServiceRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListServiceRecordResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.customer_id):
            query['customerId'] = request.customer_id
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.order_no):
            query['orderNo'] = request.order_no
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='ListServiceRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-records',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListServiceRecordResponse(),
            self.execute(params, req, runtime)
        )

    async def list_service_record_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListServiceRecordRequest,
        headers: dingtalkdvi__1__0_models.ListServiceRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListServiceRecordResponse:
        """
        @summary 分页查询服务记录
        
        @param request: ListServiceRecordRequest
        @param headers: ListServiceRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListServiceRecordResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.customer_id):
            query['customerId'] = request.customer_id
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.order_no):
            query['orderNo'] = request.order_no
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='ListServiceRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-records',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListServiceRecordResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_service_record(
        self,
        request: dingtalkdvi__1__0_models.ListServiceRecordRequest,
    ) -> dingtalkdvi__1__0_models.ListServiceRecordResponse:
        """
        @summary 分页查询服务记录
        
        @param request: ListServiceRecordRequest
        @return: ListServiceRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListServiceRecordHeaders()
        return self.list_service_record_with_options(request, headers, runtime)

    async def list_service_record_async(
        self,
        request: dingtalkdvi__1__0_models.ListServiceRecordRequest,
    ) -> dingtalkdvi__1__0_models.ListServiceRecordResponse:
        """
        @summary 分页查询服务记录
        
        @param request: ListServiceRecordRequest
        @return: ListServiceRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListServiceRecordHeaders()
        return await self.list_service_record_with_options_async(request, headers, runtime)

    def list_service_todo_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListServiceTodoRequest,
        headers: dingtalkdvi__1__0_models.ListServiceTodoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListServiceTodoResponse:
        """
        @summary 查询服务记录待办列表
        
        @param request: ListServiceTodoRequest
        @param headers: ListServiceTodoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListServiceTodoResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='ListServiceTodo',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-todos',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListServiceTodoResponse(),
            self.execute(params, req, runtime)
        )

    async def list_service_todo_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListServiceTodoRequest,
        headers: dingtalkdvi__1__0_models.ListServiceTodoHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListServiceTodoResponse:
        """
        @summary 查询服务记录待办列表
        
        @param request: ListServiceTodoRequest
        @param headers: ListServiceTodoHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListServiceTodoResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='ListServiceTodo',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-todos',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListServiceTodoResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_service_todo(
        self,
        request: dingtalkdvi__1__0_models.ListServiceTodoRequest,
    ) -> dingtalkdvi__1__0_models.ListServiceTodoResponse:
        """
        @summary 查询服务记录待办列表
        
        @param request: ListServiceTodoRequest
        @return: ListServiceTodoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListServiceTodoHeaders()
        return self.list_service_todo_with_options(request, headers, runtime)

    async def list_service_todo_async(
        self,
        request: dingtalkdvi__1__0_models.ListServiceTodoRequest,
    ) -> dingtalkdvi__1__0_models.ListServiceTodoResponse:
        """
        @summary 查询服务记录待办列表
        
        @param request: ListServiceTodoRequest
        @return: ListServiceTodoResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListServiceTodoHeaders()
        return await self.list_service_todo_with_options_async(request, headers, runtime)

    def list_team_with_options(
        self,
        request: dingtalkdvi__1__0_models.ListTeamRequest,
        headers: dingtalkdvi__1__0_models.ListTeamHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListTeamResponse:
        """
        @summary 查询团队列表
        
        @param request: ListTeamRequest
        @param headers: ListTeamHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListTeamResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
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
            action='ListTeam',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListTeamResponse(),
            self.execute(params, req, runtime)
        )

    async def list_team_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ListTeamRequest,
        headers: dingtalkdvi__1__0_models.ListTeamHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ListTeamResponse:
        """
        @summary 查询团队列表
        
        @param request: ListTeamRequest
        @param headers: ListTeamHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListTeamResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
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
            action='ListTeam',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ListTeamResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_team(
        self,
        request: dingtalkdvi__1__0_models.ListTeamRequest,
    ) -> dingtalkdvi__1__0_models.ListTeamResponse:
        """
        @summary 查询团队列表
        
        @param request: ListTeamRequest
        @return: ListTeamResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListTeamHeaders()
        return self.list_team_with_options(request, headers, runtime)

    async def list_team_async(
        self,
        request: dingtalkdvi__1__0_models.ListTeamRequest,
    ) -> dingtalkdvi__1__0_models.ListTeamResponse:
        """
        @summary 查询团队列表
        
        @param request: ListTeamRequest
        @return: ListTeamResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ListTeamHeaders()
        return await self.list_team_with_options_async(request, headers, runtime)

    def manage_team_member_with_options(
        self,
        request: dingtalkdvi__1__0_models.ManageTeamMemberRequest,
        headers: dingtalkdvi__1__0_models.ManageTeamMemberHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ManageTeamMemberResponse:
        """
        @summary 团队成员管理
        
        @param request: ManageTeamMemberRequest
        @param headers: ManageTeamMemberHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ManageTeamMemberResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.add_members):
            body['addMembers'] = request.add_members
        if not UtilClient.is_unset(request.remove_members):
            body['removeMembers'] = request.remove_members
        if not UtilClient.is_unset(request.team_code):
            body['teamCode'] = request.team_code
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
            action='ManageTeamMember',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams/members',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ManageTeamMemberResponse(),
            self.execute(params, req, runtime)
        )

    async def manage_team_member_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.ManageTeamMemberRequest,
        headers: dingtalkdvi__1__0_models.ManageTeamMemberHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.ManageTeamMemberResponse:
        """
        @summary 团队成员管理
        
        @param request: ManageTeamMemberRequest
        @param headers: ManageTeamMemberHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ManageTeamMemberResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.add_members):
            body['addMembers'] = request.add_members
        if not UtilClient.is_unset(request.remove_members):
            body['removeMembers'] = request.remove_members
        if not UtilClient.is_unset(request.team_code):
            body['teamCode'] = request.team_code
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
            action='ManageTeamMember',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams/members',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.ManageTeamMemberResponse(),
            await self.execute_async(params, req, runtime)
        )

    def manage_team_member(
        self,
        request: dingtalkdvi__1__0_models.ManageTeamMemberRequest,
    ) -> dingtalkdvi__1__0_models.ManageTeamMemberResponse:
        """
        @summary 团队成员管理
        
        @param request: ManageTeamMemberRequest
        @return: ManageTeamMemberResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ManageTeamMemberHeaders()
        return self.manage_team_member_with_options(request, headers, runtime)

    async def manage_team_member_async(
        self,
        request: dingtalkdvi__1__0_models.ManageTeamMemberRequest,
    ) -> dingtalkdvi__1__0_models.ManageTeamMemberResponse:
        """
        @summary 团队成员管理
        
        @param request: ManageTeamMemberRequest
        @return: ManageTeamMemberResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.ManageTeamMemberHeaders()
        return await self.manage_team_member_with_options_async(request, headers, runtime)

    def page_kanjian_record_analysis_with_options(
        self,
        request: dingtalkdvi__1__0_models.PageKanjianRecordAnalysisRequest,
        headers: dingtalkdvi__1__0_models.PageKanjianRecordAnalysisHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.PageKanjianRecordAnalysisResponse:
        """
        @summary 分页拉取看鉴记录的关键识别结果
        
        @param request: PageKanjianRecordAnalysisRequest
        @param headers: PageKanjianRecordAnalysisHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: PageKanjianRecordAnalysisResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='PageKanjianRecordAnalysis',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/analysis',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.PageKanjianRecordAnalysisResponse(),
            self.execute(params, req, runtime)
        )

    async def page_kanjian_record_analysis_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.PageKanjianRecordAnalysisRequest,
        headers: dingtalkdvi__1__0_models.PageKanjianRecordAnalysisHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.PageKanjianRecordAnalysisResponse:
        """
        @summary 分页拉取看鉴记录的关键识别结果
        
        @param request: PageKanjianRecordAnalysisRequest
        @param headers: PageKanjianRecordAnalysisHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: PageKanjianRecordAnalysisResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='PageKanjianRecordAnalysis',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/analysis',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.PageKanjianRecordAnalysisResponse(),
            await self.execute_async(params, req, runtime)
        )

    def page_kanjian_record_analysis(
        self,
        request: dingtalkdvi__1__0_models.PageKanjianRecordAnalysisRequest,
    ) -> dingtalkdvi__1__0_models.PageKanjianRecordAnalysisResponse:
        """
        @summary 分页拉取看鉴记录的关键识别结果
        
        @param request: PageKanjianRecordAnalysisRequest
        @return: PageKanjianRecordAnalysisResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.PageKanjianRecordAnalysisHeaders()
        return self.page_kanjian_record_analysis_with_options(request, headers, runtime)

    async def page_kanjian_record_analysis_async(
        self,
        request: dingtalkdvi__1__0_models.PageKanjianRecordAnalysisRequest,
    ) -> dingtalkdvi__1__0_models.PageKanjianRecordAnalysisResponse:
        """
        @summary 分页拉取看鉴记录的关键识别结果
        
        @param request: PageKanjianRecordAnalysisRequest
        @return: PageKanjianRecordAnalysisResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.PageKanjianRecordAnalysisHeaders()
        return await self.page_kanjian_record_analysis_with_options_async(request, headers, runtime)

    def page_kanjian_record_process_with_options(
        self,
        request: dingtalkdvi__1__0_models.PageKanjianRecordProcessRequest,
        headers: dingtalkdvi__1__0_models.PageKanjianRecordProcessHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.PageKanjianRecordProcessResponse:
        """
        @summary 分页拉取看鉴记录的过程记录结果
        
        @param request: PageKanjianRecordProcessRequest
        @param headers: PageKanjianRecordProcessHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: PageKanjianRecordProcessResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='PageKanjianRecordProcess',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/process',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.PageKanjianRecordProcessResponse(),
            self.execute(params, req, runtime)
        )

    async def page_kanjian_record_process_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.PageKanjianRecordProcessRequest,
        headers: dingtalkdvi__1__0_models.PageKanjianRecordProcessHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.PageKanjianRecordProcessResponse:
        """
        @summary 分页拉取看鉴记录的过程记录结果
        
        @param request: PageKanjianRecordProcessRequest
        @param headers: PageKanjianRecordProcessHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: PageKanjianRecordProcessResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.cursor):
            query['cursor'] = request.cursor
        if not UtilClient.is_unset(request.page_size):
            query['pageSize'] = request.page_size
        if not UtilClient.is_unset(request.record_id):
            query['recordId'] = request.record_id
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
            action='PageKanjianRecordProcess',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/process',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.PageKanjianRecordProcessResponse(),
            await self.execute_async(params, req, runtime)
        )

    def page_kanjian_record_process(
        self,
        request: dingtalkdvi__1__0_models.PageKanjianRecordProcessRequest,
    ) -> dingtalkdvi__1__0_models.PageKanjianRecordProcessResponse:
        """
        @summary 分页拉取看鉴记录的过程记录结果
        
        @param request: PageKanjianRecordProcessRequest
        @return: PageKanjianRecordProcessResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.PageKanjianRecordProcessHeaders()
        return self.page_kanjian_record_process_with_options(request, headers, runtime)

    async def page_kanjian_record_process_async(
        self,
        request: dingtalkdvi__1__0_models.PageKanjianRecordProcessRequest,
    ) -> dingtalkdvi__1__0_models.PageKanjianRecordProcessResponse:
        """
        @summary 分页拉取看鉴记录的过程记录结果
        
        @param request: PageKanjianRecordProcessRequest
        @return: PageKanjianRecordProcessResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.PageKanjianRecordProcessHeaders()
        return await self.page_kanjian_record_process_with_options_async(request, headers, runtime)

    def query_asr_task_with_options(
        self,
        request: dingtalkdvi__1__0_models.QueryAsrTaskRequest,
        headers: dingtalkdvi__1__0_models.QueryAsrTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryAsrTaskResponse:
        """
        @summary 查询asr结果
        
        @param request: QueryAsrTaskRequest
        @param headers: QueryAsrTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryAsrTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.task_id):
            query['taskId'] = request.task_id
        if not UtilClient.is_unset(request.union_id):
            query['unionId'] = request.union_id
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
            action='QueryAsrTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/asr/query',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryAsrTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def query_asr_task_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.QueryAsrTaskRequest,
        headers: dingtalkdvi__1__0_models.QueryAsrTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryAsrTaskResponse:
        """
        @summary 查询asr结果
        
        @param request: QueryAsrTaskRequest
        @param headers: QueryAsrTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryAsrTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.task_id):
            query['taskId'] = request.task_id
        if not UtilClient.is_unset(request.union_id):
            query['unionId'] = request.union_id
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
            action='QueryAsrTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/asr/query',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryAsrTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_asr_task(
        self,
        request: dingtalkdvi__1__0_models.QueryAsrTaskRequest,
    ) -> dingtalkdvi__1__0_models.QueryAsrTaskResponse:
        """
        @summary 查询asr结果
        
        @param request: QueryAsrTaskRequest
        @return: QueryAsrTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryAsrTaskHeaders()
        return self.query_asr_task_with_options(request, headers, runtime)

    async def query_asr_task_async(
        self,
        request: dingtalkdvi__1__0_models.QueryAsrTaskRequest,
    ) -> dingtalkdvi__1__0_models.QueryAsrTaskResponse:
        """
        @summary 查询asr结果
        
        @param request: QueryAsrTaskRequest
        @return: QueryAsrTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryAsrTaskHeaders()
        return await self.query_asr_task_with_options_async(request, headers, runtime)

    def query_audio_file_with_options(
        self,
        request: dingtalkdvi__1__0_models.QueryAudioFileRequest,
        headers: dingtalkdvi__1__0_models.QueryAudioFileHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryAudioFileResponse:
        """
        @summary 分页查询指定设备的音频文件列表
        
        @param request: QueryAudioFileRequest
        @param headers: QueryAudioFileHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryAudioFileResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.end_timestamp):
            body['endTimestamp'] = request.end_timestamp
        if not UtilClient.is_unset(request.max_results):
            body['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
        if not UtilClient.is_unset(request.start_timestamp):
            body['startTimestamp'] = request.start_timestamp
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
            action='QueryAudioFile',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/audio/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryAudioFileResponse(),
            self.execute(params, req, runtime)
        )

    async def query_audio_file_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.QueryAudioFileRequest,
        headers: dingtalkdvi__1__0_models.QueryAudioFileHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryAudioFileResponse:
        """
        @summary 分页查询指定设备的音频文件列表
        
        @param request: QueryAudioFileRequest
        @param headers: QueryAudioFileHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryAudioFileResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.end_timestamp):
            body['endTimestamp'] = request.end_timestamp
        if not UtilClient.is_unset(request.max_results):
            body['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
        if not UtilClient.is_unset(request.start_timestamp):
            body['startTimestamp'] = request.start_timestamp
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
            action='QueryAudioFile',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/audio/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryAudioFileResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_audio_file(
        self,
        request: dingtalkdvi__1__0_models.QueryAudioFileRequest,
    ) -> dingtalkdvi__1__0_models.QueryAudioFileResponse:
        """
        @summary 分页查询指定设备的音频文件列表
        
        @param request: QueryAudioFileRequest
        @return: QueryAudioFileResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryAudioFileHeaders()
        return self.query_audio_file_with_options(request, headers, runtime)

    async def query_audio_file_async(
        self,
        request: dingtalkdvi__1__0_models.QueryAudioFileRequest,
    ) -> dingtalkdvi__1__0_models.QueryAudioFileResponse:
        """
        @summary 分页查询指定设备的音频文件列表
        
        @param request: QueryAudioFileRequest
        @return: QueryAudioFileResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryAudioFileHeaders()
        return await self.query_audio_file_with_options_async(request, headers, runtime)

    def query_device_detail_with_options(
        self,
        request: dingtalkdvi__1__0_models.QueryDeviceDetailRequest,
        headers: dingtalkdvi__1__0_models.QueryDeviceDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryDeviceDetailResponse:
        """
        @summary 批量获取设备详情
        
        @param request: QueryDeviceDetailRequest
        @param headers: QueryDeviceDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryDeviceDetailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.sn_list):
            body['snList'] = request.sn_list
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
            action='QueryDeviceDetail',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryDeviceDetailResponse(),
            self.execute(params, req, runtime)
        )

    async def query_device_detail_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.QueryDeviceDetailRequest,
        headers: dingtalkdvi__1__0_models.QueryDeviceDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryDeviceDetailResponse:
        """
        @summary 批量获取设备详情
        
        @param request: QueryDeviceDetailRequest
        @param headers: QueryDeviceDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryDeviceDetailResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.sn_list):
            body['snList'] = request.sn_list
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
            action='QueryDeviceDetail',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryDeviceDetailResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_device_detail(
        self,
        request: dingtalkdvi__1__0_models.QueryDeviceDetailRequest,
    ) -> dingtalkdvi__1__0_models.QueryDeviceDetailResponse:
        """
        @summary 批量获取设备详情
        
        @param request: QueryDeviceDetailRequest
        @return: QueryDeviceDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryDeviceDetailHeaders()
        return self.query_device_detail_with_options(request, headers, runtime)

    async def query_device_detail_async(
        self,
        request: dingtalkdvi__1__0_models.QueryDeviceDetailRequest,
    ) -> dingtalkdvi__1__0_models.QueryDeviceDetailResponse:
        """
        @summary 批量获取设备详情
        
        @param request: QueryDeviceDetailRequest
        @return: QueryDeviceDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryDeviceDetailHeaders()
        return await self.query_device_detail_with_options_async(request, headers, runtime)

    def query_device_status_with_options(
        self,
        request: dingtalkdvi__1__0_models.QueryDeviceStatusRequest,
        headers: dingtalkdvi__1__0_models.QueryDeviceStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryDeviceStatusResponse:
        """
        @summary 查询设备属性
        
        @param request: QueryDeviceStatusRequest
        @param headers: QueryDeviceStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryDeviceStatusResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.sn_list):
            body['snList'] = request.sn_list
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
            action='QueryDeviceStatus',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/status',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryDeviceStatusResponse(),
            self.execute(params, req, runtime)
        )

    async def query_device_status_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.QueryDeviceStatusRequest,
        headers: dingtalkdvi__1__0_models.QueryDeviceStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryDeviceStatusResponse:
        """
        @summary 查询设备属性
        
        @param request: QueryDeviceStatusRequest
        @param headers: QueryDeviceStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryDeviceStatusResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_type):
            body['deviceType'] = request.device_type
        if not UtilClient.is_unset(request.sn_list):
            body['snList'] = request.sn_list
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
            action='QueryDeviceStatus',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/status',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryDeviceStatusResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_device_status(
        self,
        request: dingtalkdvi__1__0_models.QueryDeviceStatusRequest,
    ) -> dingtalkdvi__1__0_models.QueryDeviceStatusResponse:
        """
        @summary 查询设备属性
        
        @param request: QueryDeviceStatusRequest
        @return: QueryDeviceStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryDeviceStatusHeaders()
        return self.query_device_status_with_options(request, headers, runtime)

    async def query_device_status_async(
        self,
        request: dingtalkdvi__1__0_models.QueryDeviceStatusRequest,
    ) -> dingtalkdvi__1__0_models.QueryDeviceStatusResponse:
        """
        @summary 查询设备属性
        
        @param request: QueryDeviceStatusRequest
        @return: QueryDeviceStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryDeviceStatusHeaders()
        return await self.query_device_status_with_options_async(request, headers, runtime)

    def query_file_info_by_minutes_id_with_options(
        self,
        request: dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdRequest,
        headers: dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdResponse:
        """
        @summary 根据听记ID获取A1音频文件信息
        
        @param request: QueryFileInfoByMinutesIdRequest
        @param headers: QueryFileInfoByMinutesIdHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryFileInfoByMinutesIdResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.minutes_id):
            query['minutesId'] = request.minutes_id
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
            action='QueryFileInfoByMinutesId',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/audios/minutes',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdResponse(),
            self.execute(params, req, runtime)
        )

    async def query_file_info_by_minutes_id_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdRequest,
        headers: dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdResponse:
        """
        @summary 根据听记ID获取A1音频文件信息
        
        @param request: QueryFileInfoByMinutesIdRequest
        @param headers: QueryFileInfoByMinutesIdHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryFileInfoByMinutesIdResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.minutes_id):
            query['minutesId'] = request.minutes_id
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
            action='QueryFileInfoByMinutesId',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/audios/minutes',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_file_info_by_minutes_id(
        self,
        request: dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdRequest,
    ) -> dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdResponse:
        """
        @summary 根据听记ID获取A1音频文件信息
        
        @param request: QueryFileInfoByMinutesIdRequest
        @return: QueryFileInfoByMinutesIdResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdHeaders()
        return self.query_file_info_by_minutes_id_with_options(request, headers, runtime)

    async def query_file_info_by_minutes_id_async(
        self,
        request: dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdRequest,
    ) -> dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdResponse:
        """
        @summary 根据听记ID获取A1音频文件信息
        
        @param request: QueryFileInfoByMinutesIdRequest
        @return: QueryFileInfoByMinutesIdResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryFileInfoByMinutesIdHeaders()
        return await self.query_file_info_by_minutes_id_with_options_async(request, headers, runtime)

    def query_raw_audio_file_with_options(
        self,
        request: dingtalkdvi__1__0_models.QueryRawAudioFileRequest,
        headers: dingtalkdvi__1__0_models.QueryRawAudioFileHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryRawAudioFileResponse:
        """
        @summary 分页查询指定设备的完整原始录音文件
        
        @param request: QueryRawAudioFileRequest
        @param headers: QueryRawAudioFileHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryRawAudioFileResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.end_timestamp):
            query['endTimestamp'] = request.end_timestamp
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.sn):
            query['sn'] = request.sn
        if not UtilClient.is_unset(request.start_timestamp):
            query['startTimestamp'] = request.start_timestamp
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
            action='QueryRawAudioFile',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/audio/raw/files',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryRawAudioFileResponse(),
            self.execute(params, req, runtime)
        )

    async def query_raw_audio_file_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.QueryRawAudioFileRequest,
        headers: dingtalkdvi__1__0_models.QueryRawAudioFileHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryRawAudioFileResponse:
        """
        @summary 分页查询指定设备的完整原始录音文件
        
        @param request: QueryRawAudioFileRequest
        @param headers: QueryRawAudioFileHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryRawAudioFileResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.end_timestamp):
            query['endTimestamp'] = request.end_timestamp
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.sn):
            query['sn'] = request.sn
        if not UtilClient.is_unset(request.start_timestamp):
            query['startTimestamp'] = request.start_timestamp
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
            action='QueryRawAudioFile',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/audio/raw/files',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryRawAudioFileResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_raw_audio_file(
        self,
        request: dingtalkdvi__1__0_models.QueryRawAudioFileRequest,
    ) -> dingtalkdvi__1__0_models.QueryRawAudioFileResponse:
        """
        @summary 分页查询指定设备的完整原始录音文件
        
        @param request: QueryRawAudioFileRequest
        @return: QueryRawAudioFileResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryRawAudioFileHeaders()
        return self.query_raw_audio_file_with_options(request, headers, runtime)

    async def query_raw_audio_file_async(
        self,
        request: dingtalkdvi__1__0_models.QueryRawAudioFileRequest,
    ) -> dingtalkdvi__1__0_models.QueryRawAudioFileResponse:
        """
        @summary 分页查询指定设备的完整原始录音文件
        
        @param request: QueryRawAudioFileRequest
        @return: QueryRawAudioFileResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryRawAudioFileHeaders()
        return await self.query_raw_audio_file_with_options_async(request, headers, runtime)

    def query_sales_insights_with_options(
        self,
        tmp_req: dingtalkdvi__1__0_models.QuerySalesInsightsRequest,
        headers: dingtalkdvi__1__0_models.QuerySalesInsightsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QuerySalesInsightsResponse:
        """
        @summary 查询销售洞察数据
        
        @param tmp_req: QuerySalesInsightsRequest
        @param headers: QuerySalesInsightsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QuerySalesInsightsResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.QuerySalesInsightsShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.user_id_list):
            request.user_id_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.user_id_list, 'userIdList', 'json')
        query = {}
        if not UtilClient.is_unset(request.analysis_date):
            query['analysisDate'] = request.analysis_date
        if not UtilClient.is_unset(request.user_id_list_shrink):
            query['userIdList'] = request.user_id_list_shrink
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
            action='QuerySalesInsights',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/sales/insights',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QuerySalesInsightsResponse(),
            self.execute(params, req, runtime)
        )

    async def query_sales_insights_with_options_async(
        self,
        tmp_req: dingtalkdvi__1__0_models.QuerySalesInsightsRequest,
        headers: dingtalkdvi__1__0_models.QuerySalesInsightsHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QuerySalesInsightsResponse:
        """
        @summary 查询销售洞察数据
        
        @param tmp_req: QuerySalesInsightsRequest
        @param headers: QuerySalesInsightsHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QuerySalesInsightsResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.QuerySalesInsightsShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.user_id_list):
            request.user_id_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.user_id_list, 'userIdList', 'json')
        query = {}
        if not UtilClient.is_unset(request.analysis_date):
            query['analysisDate'] = request.analysis_date
        if not UtilClient.is_unset(request.user_id_list_shrink):
            query['userIdList'] = request.user_id_list_shrink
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
            action='QuerySalesInsights',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/sales/insights',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QuerySalesInsightsResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_sales_insights(
        self,
        request: dingtalkdvi__1__0_models.QuerySalesInsightsRequest,
    ) -> dingtalkdvi__1__0_models.QuerySalesInsightsResponse:
        """
        @summary 查询销售洞察数据
        
        @param request: QuerySalesInsightsRequest
        @return: QuerySalesInsightsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QuerySalesInsightsHeaders()
        return self.query_sales_insights_with_options(request, headers, runtime)

    async def query_sales_insights_async(
        self,
        request: dingtalkdvi__1__0_models.QuerySalesInsightsRequest,
    ) -> dingtalkdvi__1__0_models.QuerySalesInsightsResponse:
        """
        @summary 查询销售洞察数据
        
        @param request: QuerySalesInsightsRequest
        @return: QuerySalesInsightsResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QuerySalesInsightsHeaders()
        return await self.query_sales_insights_with_options_async(request, headers, runtime)

    def query_service_record_location_with_options(
        self,
        tmp_req: dingtalkdvi__1__0_models.QueryServiceRecordLocationRequest,
        headers: dingtalkdvi__1__0_models.QueryServiceRecordLocationHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryServiceRecordLocationResponse:
        """
        @summary 查询服务记录定位信息
        
        @param tmp_req: QueryServiceRecordLocationRequest
        @param headers: QueryServiceRecordLocationHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryServiceRecordLocationResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.QueryServiceRecordLocationShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.record_id_list):
            request.record_id_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.record_id_list, 'recordIdList', 'json')
        query = {}
        if not UtilClient.is_unset(request.location_amount_limit):
            query['locationAmountLimit'] = request.location_amount_limit
        if not UtilClient.is_unset(request.record_id_list_shrink):
            query['recordIdList'] = request.record_id_list_shrink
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
            action='QueryServiceRecordLocation',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-record/location',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryServiceRecordLocationResponse(),
            self.execute(params, req, runtime)
        )

    async def query_service_record_location_with_options_async(
        self,
        tmp_req: dingtalkdvi__1__0_models.QueryServiceRecordLocationRequest,
        headers: dingtalkdvi__1__0_models.QueryServiceRecordLocationHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryServiceRecordLocationResponse:
        """
        @summary 查询服务记录定位信息
        
        @param tmp_req: QueryServiceRecordLocationRequest
        @param headers: QueryServiceRecordLocationHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryServiceRecordLocationResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.QueryServiceRecordLocationShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.record_id_list):
            request.record_id_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.record_id_list, 'recordIdList', 'json')
        query = {}
        if not UtilClient.is_unset(request.location_amount_limit):
            query['locationAmountLimit'] = request.location_amount_limit
        if not UtilClient.is_unset(request.record_id_list_shrink):
            query['recordIdList'] = request.record_id_list_shrink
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
            action='QueryServiceRecordLocation',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-record/location',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryServiceRecordLocationResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_service_record_location(
        self,
        request: dingtalkdvi__1__0_models.QueryServiceRecordLocationRequest,
    ) -> dingtalkdvi__1__0_models.QueryServiceRecordLocationResponse:
        """
        @summary 查询服务记录定位信息
        
        @param request: QueryServiceRecordLocationRequest
        @return: QueryServiceRecordLocationResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryServiceRecordLocationHeaders()
        return self.query_service_record_location_with_options(request, headers, runtime)

    async def query_service_record_location_async(
        self,
        request: dingtalkdvi__1__0_models.QueryServiceRecordLocationRequest,
    ) -> dingtalkdvi__1__0_models.QueryServiceRecordLocationResponse:
        """
        @summary 查询服务记录定位信息
        
        @param request: QueryServiceRecordLocationRequest
        @return: QueryServiceRecordLocationResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryServiceRecordLocationHeaders()
        return await self.query_service_record_location_with_options_async(request, headers, runtime)

    def query_staff_statistic_data_with_options(
        self,
        request: dingtalkdvi__1__0_models.QueryStaffStatisticDataRequest,
        headers: dingtalkdvi__1__0_models.QueryStaffStatisticDataHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryStaffStatisticDataResponse:
        """
        @summary 分页查询员工统计数据
        
        @param request: QueryStaffStatisticDataRequest
        @param headers: QueryStaffStatisticDataHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryStaffStatisticDataResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.day):
            query['day'] = request.day
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='QueryStaffStatisticData',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/data/staff',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryStaffStatisticDataResponse(),
            self.execute(params, req, runtime)
        )

    async def query_staff_statistic_data_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.QueryStaffStatisticDataRequest,
        headers: dingtalkdvi__1__0_models.QueryStaffStatisticDataHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryStaffStatisticDataResponse:
        """
        @summary 分页查询员工统计数据
        
        @param request: QueryStaffStatisticDataRequest
        @param headers: QueryStaffStatisticDataHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryStaffStatisticDataResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.day):
            query['day'] = request.day
        if not UtilClient.is_unset(request.max_results):
            query['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.next_token):
            query['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.team_code):
            query['teamCode'] = request.team_code
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='QueryStaffStatisticData',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/data/staff',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryStaffStatisticDataResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_staff_statistic_data(
        self,
        request: dingtalkdvi__1__0_models.QueryStaffStatisticDataRequest,
    ) -> dingtalkdvi__1__0_models.QueryStaffStatisticDataResponse:
        """
        @summary 分页查询员工统计数据
        
        @param request: QueryStaffStatisticDataRequest
        @return: QueryStaffStatisticDataResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryStaffStatisticDataHeaders()
        return self.query_staff_statistic_data_with_options(request, headers, runtime)

    async def query_staff_statistic_data_async(
        self,
        request: dingtalkdvi__1__0_models.QueryStaffStatisticDataRequest,
    ) -> dingtalkdvi__1__0_models.QueryStaffStatisticDataResponse:
        """
        @summary 分页查询员工统计数据
        
        @param request: QueryStaffStatisticDataRequest
        @return: QueryStaffStatisticDataResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryStaffStatisticDataHeaders()
        return await self.query_staff_statistic_data_with_options_async(request, headers, runtime)

    def query_user_bind_device_location_with_options(
        self,
        tmp_req: dingtalkdvi__1__0_models.QueryUserBindDeviceLocationRequest,
        headers: dingtalkdvi__1__0_models.QueryUserBindDeviceLocationHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryUserBindDeviceLocationResponse:
        """
        @summary 批量查询用户绑定设备位置的信息
        
        @param tmp_req: QueryUserBindDeviceLocationRequest
        @param headers: QueryUserBindDeviceLocationHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryUserBindDeviceLocationResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.QueryUserBindDeviceLocationShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.user_id_list):
            request.user_id_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.user_id_list, 'userIdList', 'json')
        query = {}
        if not UtilClient.is_unset(request.user_id_list_shrink):
            query['userIdList'] = request.user_id_list_shrink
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
            action='QueryUserBindDeviceLocation',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/user/location',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryUserBindDeviceLocationResponse(),
            self.execute(params, req, runtime)
        )

    async def query_user_bind_device_location_with_options_async(
        self,
        tmp_req: dingtalkdvi__1__0_models.QueryUserBindDeviceLocationRequest,
        headers: dingtalkdvi__1__0_models.QueryUserBindDeviceLocationHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryUserBindDeviceLocationResponse:
        """
        @summary 批量查询用户绑定设备位置的信息
        
        @param tmp_req: QueryUserBindDeviceLocationRequest
        @param headers: QueryUserBindDeviceLocationHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryUserBindDeviceLocationResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.QueryUserBindDeviceLocationShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.user_id_list):
            request.user_id_list_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.user_id_list, 'userIdList', 'json')
        query = {}
        if not UtilClient.is_unset(request.user_id_list_shrink):
            query['userIdList'] = request.user_id_list_shrink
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
            action='QueryUserBindDeviceLocation',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/user/location',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryUserBindDeviceLocationResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_user_bind_device_location(
        self,
        request: dingtalkdvi__1__0_models.QueryUserBindDeviceLocationRequest,
    ) -> dingtalkdvi__1__0_models.QueryUserBindDeviceLocationResponse:
        """
        @summary 批量查询用户绑定设备位置的信息
        
        @param request: QueryUserBindDeviceLocationRequest
        @return: QueryUserBindDeviceLocationResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryUserBindDeviceLocationHeaders()
        return self.query_user_bind_device_location_with_options(request, headers, runtime)

    async def query_user_bind_device_location_async(
        self,
        request: dingtalkdvi__1__0_models.QueryUserBindDeviceLocationRequest,
    ) -> dingtalkdvi__1__0_models.QueryUserBindDeviceLocationResponse:
        """
        @summary 批量查询用户绑定设备位置的信息
        
        @param request: QueryUserBindDeviceLocationRequest
        @return: QueryUserBindDeviceLocationResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryUserBindDeviceLocationHeaders()
        return await self.query_user_bind_device_location_with_options_async(request, headers, runtime)

    def query_user_device_location_with_options(
        self,
        request: dingtalkdvi__1__0_models.QueryUserDeviceLocationRequest,
        headers: dingtalkdvi__1__0_models.QueryUserDeviceLocationHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryUserDeviceLocationResponse:
        """
        @summary 根据员工 userId 查询其当前绑定设备在指定时间范围内的位置（轨迹）信息
        
        @param request: QueryUserDeviceLocationRequest
        @param headers: QueryUserDeviceLocationHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryUserDeviceLocationResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.sn):
            query['sn'] = request.sn
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='QueryUserDeviceLocation',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/queryUserDeviceLocation',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryUserDeviceLocationResponse(),
            self.execute(params, req, runtime)
        )

    async def query_user_device_location_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.QueryUserDeviceLocationRequest,
        headers: dingtalkdvi__1__0_models.QueryUserDeviceLocationHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.QueryUserDeviceLocationResponse:
        """
        @summary 根据员工 userId 查询其当前绑定设备在指定时间范围内的位置（轨迹）信息
        
        @param request: QueryUserDeviceLocationRequest
        @param headers: QueryUserDeviceLocationHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryUserDeviceLocationResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.end_time):
            query['endTime'] = request.end_time
        if not UtilClient.is_unset(request.sn):
            query['sn'] = request.sn
        if not UtilClient.is_unset(request.start_time):
            query['startTime'] = request.start_time
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='QueryUserDeviceLocation',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/device/queryUserDeviceLocation',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.QueryUserDeviceLocationResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_user_device_location(
        self,
        request: dingtalkdvi__1__0_models.QueryUserDeviceLocationRequest,
    ) -> dingtalkdvi__1__0_models.QueryUserDeviceLocationResponse:
        """
        @summary 根据员工 userId 查询其当前绑定设备在指定时间范围内的位置（轨迹）信息
        
        @param request: QueryUserDeviceLocationRequest
        @return: QueryUserDeviceLocationResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryUserDeviceLocationHeaders()
        return self.query_user_device_location_with_options(request, headers, runtime)

    async def query_user_device_location_async(
        self,
        request: dingtalkdvi__1__0_models.QueryUserDeviceLocationRequest,
    ) -> dingtalkdvi__1__0_models.QueryUserDeviceLocationResponse:
        """
        @summary 根据员工 userId 查询其当前绑定设备在指定时间范围内的位置（轨迹）信息
        
        @param request: QueryUserDeviceLocationRequest
        @return: QueryUserDeviceLocationResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.QueryUserDeviceLocationHeaders()
        return await self.query_user_device_location_with_options_async(request, headers, runtime)

    def start_kanjian_recording_with_options(
        self,
        request: dingtalkdvi__1__0_models.StartKanjianRecordingRequest,
        headers: dingtalkdvi__1__0_models.StartKanjianRecordingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.StartKanjianRecordingResponse:
        """
        @summary BV 设备开始录制
        
        @param request: StartKanjianRecordingRequest
        @param headers: StartKanjianRecordingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: StartKanjianRecordingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_sn):
            body['deviceSn'] = request.device_sn
        if not UtilClient.is_unset(request.main_task_id):
            body['mainTaskId'] = request.main_task_id
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.title):
            body['title'] = request.title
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
            action='StartKanjianRecording',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/recordings/start',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.StartKanjianRecordingResponse(),
            self.execute(params, req, runtime)
        )

    async def start_kanjian_recording_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.StartKanjianRecordingRequest,
        headers: dingtalkdvi__1__0_models.StartKanjianRecordingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.StartKanjianRecordingResponse:
        """
        @summary BV 设备开始录制
        
        @param request: StartKanjianRecordingRequest
        @param headers: StartKanjianRecordingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: StartKanjianRecordingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.device_sn):
            body['deviceSn'] = request.device_sn
        if not UtilClient.is_unset(request.main_task_id):
            body['mainTaskId'] = request.main_task_id
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.title):
            body['title'] = request.title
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
            action='StartKanjianRecording',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/recordings/start',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.StartKanjianRecordingResponse(),
            await self.execute_async(params, req, runtime)
        )

    def start_kanjian_recording(
        self,
        request: dingtalkdvi__1__0_models.StartKanjianRecordingRequest,
    ) -> dingtalkdvi__1__0_models.StartKanjianRecordingResponse:
        """
        @summary BV 设备开始录制
        
        @param request: StartKanjianRecordingRequest
        @return: StartKanjianRecordingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.StartKanjianRecordingHeaders()
        return self.start_kanjian_recording_with_options(request, headers, runtime)

    async def start_kanjian_recording_async(
        self,
        request: dingtalkdvi__1__0_models.StartKanjianRecordingRequest,
    ) -> dingtalkdvi__1__0_models.StartKanjianRecordingResponse:
        """
        @summary BV 设备开始录制
        
        @param request: StartKanjianRecordingRequest
        @return: StartKanjianRecordingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.StartKanjianRecordingHeaders()
        return await self.start_kanjian_recording_with_options_async(request, headers, runtime)

    def stop_kanjian_recording_with_options(
        self,
        request: dingtalkdvi__1__0_models.StopKanjianRecordingRequest,
        headers: dingtalkdvi__1__0_models.StopKanjianRecordingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.StopKanjianRecordingResponse:
        """
        @summary BV 设备结束录制
        
        @param request: StopKanjianRecordingRequest
        @param headers: StopKanjianRecordingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: StopKanjianRecordingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.session_id):
            body['sessionId'] = request.session_id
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
            action='StopKanjianRecording',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/recordings/stop',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.StopKanjianRecordingResponse(),
            self.execute(params, req, runtime)
        )

    async def stop_kanjian_recording_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.StopKanjianRecordingRequest,
        headers: dingtalkdvi__1__0_models.StopKanjianRecordingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.StopKanjianRecordingResponse:
        """
        @summary BV 设备结束录制
        
        @param request: StopKanjianRecordingRequest
        @param headers: StopKanjianRecordingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: StopKanjianRecordingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.session_id):
            body['sessionId'] = request.session_id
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
            action='StopKanjianRecording',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/recordings/stop',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.StopKanjianRecordingResponse(),
            await self.execute_async(params, req, runtime)
        )

    def stop_kanjian_recording(
        self,
        request: dingtalkdvi__1__0_models.StopKanjianRecordingRequest,
    ) -> dingtalkdvi__1__0_models.StopKanjianRecordingResponse:
        """
        @summary BV 设备结束录制
        
        @param request: StopKanjianRecordingRequest
        @return: StopKanjianRecordingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.StopKanjianRecordingHeaders()
        return self.stop_kanjian_recording_with_options(request, headers, runtime)

    async def stop_kanjian_recording_async(
        self,
        request: dingtalkdvi__1__0_models.StopKanjianRecordingRequest,
    ) -> dingtalkdvi__1__0_models.StopKanjianRecordingResponse:
        """
        @summary BV 设备结束录制
        
        @param request: StopKanjianRecordingRequest
        @return: StopKanjianRecordingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.StopKanjianRecordingHeaders()
        return await self.stop_kanjian_recording_with_options_async(request, headers, runtime)

    def submit_agent_task_with_options(
        self,
        request: dingtalkdvi__1__0_models.SubmitAgentTaskRequest,
        headers: dingtalkdvi__1__0_models.SubmitAgentTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.SubmitAgentTaskResponse:
        """
        @summary 提交agent异步任务
        
        @param request: SubmitAgentTaskRequest
        @param headers: SubmitAgentTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SubmitAgentTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.agent_code):
            query['agentCode'] = request.agent_code
        if not UtilClient.is_unset(request.biz_identify):
            query['bizIdentify'] = request.biz_identify
        if not UtilClient.is_unset(request.input):
            query['input'] = request.input
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='SubmitAgentTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/agenttask/submit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.SubmitAgentTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def submit_agent_task_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.SubmitAgentTaskRequest,
        headers: dingtalkdvi__1__0_models.SubmitAgentTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.SubmitAgentTaskResponse:
        """
        @summary 提交agent异步任务
        
        @param request: SubmitAgentTaskRequest
        @param headers: SubmitAgentTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SubmitAgentTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.agent_code):
            query['agentCode'] = request.agent_code
        if not UtilClient.is_unset(request.biz_identify):
            query['bizIdentify'] = request.biz_identify
        if not UtilClient.is_unset(request.input):
            query['input'] = request.input
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='SubmitAgentTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/agenttask/submit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.SubmitAgentTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def submit_agent_task(
        self,
        request: dingtalkdvi__1__0_models.SubmitAgentTaskRequest,
    ) -> dingtalkdvi__1__0_models.SubmitAgentTaskResponse:
        """
        @summary 提交agent异步任务
        
        @param request: SubmitAgentTaskRequest
        @return: SubmitAgentTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.SubmitAgentTaskHeaders()
        return self.submit_agent_task_with_options(request, headers, runtime)

    async def submit_agent_task_async(
        self,
        request: dingtalkdvi__1__0_models.SubmitAgentTaskRequest,
    ) -> dingtalkdvi__1__0_models.SubmitAgentTaskResponse:
        """
        @summary 提交agent异步任务
        
        @param request: SubmitAgentTaskRequest
        @return: SubmitAgentTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.SubmitAgentTaskHeaders()
        return await self.submit_agent_task_with_options_async(request, headers, runtime)

    def submit_asr_task_with_options(
        self,
        request: dingtalkdvi__1__0_models.SubmitAsrTaskRequest,
        headers: dingtalkdvi__1__0_models.SubmitAsrTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.SubmitAsrTaskResponse:
        """
        @summary asr离线任务
        
        @param request: SubmitAsrTaskRequest
        @param headers: SubmitAsrTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SubmitAsrTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_key):
            body['bizKey'] = request.biz_key
        if not UtilClient.is_unset(request.dentry_id):
            body['dentryId'] = request.dentry_id
        if not UtilClient.is_unset(request.phrases):
            body['phrases'] = request.phrases
        if not UtilClient.is_unset(request.source_language):
            body['sourceLanguage'] = request.source_language
        if not UtilClient.is_unset(request.space_id):
            body['spaceId'] = request.space_id
        if not UtilClient.is_unset(request.transcription):
            body['transcription'] = request.transcription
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
            action='SubmitAsrTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/asr/create',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.SubmitAsrTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def submit_asr_task_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.SubmitAsrTaskRequest,
        headers: dingtalkdvi__1__0_models.SubmitAsrTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.SubmitAsrTaskResponse:
        """
        @summary asr离线任务
        
        @param request: SubmitAsrTaskRequest
        @param headers: SubmitAsrTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SubmitAsrTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_key):
            body['bizKey'] = request.biz_key
        if not UtilClient.is_unset(request.dentry_id):
            body['dentryId'] = request.dentry_id
        if not UtilClient.is_unset(request.phrases):
            body['phrases'] = request.phrases
        if not UtilClient.is_unset(request.source_language):
            body['sourceLanguage'] = request.source_language
        if not UtilClient.is_unset(request.space_id):
            body['spaceId'] = request.space_id
        if not UtilClient.is_unset(request.transcription):
            body['transcription'] = request.transcription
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
            action='SubmitAsrTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/asr/create',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.SubmitAsrTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def submit_asr_task(
        self,
        request: dingtalkdvi__1__0_models.SubmitAsrTaskRequest,
    ) -> dingtalkdvi__1__0_models.SubmitAsrTaskResponse:
        """
        @summary asr离线任务
        
        @param request: SubmitAsrTaskRequest
        @return: SubmitAsrTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.SubmitAsrTaskHeaders()
        return self.submit_asr_task_with_options(request, headers, runtime)

    async def submit_asr_task_async(
        self,
        request: dingtalkdvi__1__0_models.SubmitAsrTaskRequest,
    ) -> dingtalkdvi__1__0_models.SubmitAsrTaskResponse:
        """
        @summary asr离线任务
        
        @param request: SubmitAsrTaskRequest
        @return: SubmitAsrTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.SubmitAsrTaskHeaders()
        return await self.submit_asr_task_with_options_async(request, headers, runtime)

    def submit_customer_split_data_with_options(
        self,
        tmp_req: dingtalkdvi__1__0_models.SubmitCustomerSplitDataRequest,
        headers: dingtalkdvi__1__0_models.SubmitCustomerSplitDataHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.SubmitCustomerSplitDataResponse:
        """
        @summary 提交切客数据
        
        @param tmp_req: SubmitCustomerSplitDataRequest
        @param headers: SubmitCustomerSplitDataHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SubmitCustomerSplitDataResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.SubmitCustomerSplitDataShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.split_params):
            request.split_params_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.split_params, 'splitParams', 'json')
        query = {}
        if not UtilClient.is_unset(request.split_params_shrink):
            query['splitParams'] = request.split_params_shrink
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='SubmitCustomerSplitData',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/customersplit/submit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.SubmitCustomerSplitDataResponse(),
            self.execute(params, req, runtime)
        )

    async def submit_customer_split_data_with_options_async(
        self,
        tmp_req: dingtalkdvi__1__0_models.SubmitCustomerSplitDataRequest,
        headers: dingtalkdvi__1__0_models.SubmitCustomerSplitDataHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.SubmitCustomerSplitDataResponse:
        """
        @summary 提交切客数据
        
        @param tmp_req: SubmitCustomerSplitDataRequest
        @param headers: SubmitCustomerSplitDataHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SubmitCustomerSplitDataResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.SubmitCustomerSplitDataShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.split_params):
            request.split_params_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.split_params, 'splitParams', 'json')
        query = {}
        if not UtilClient.is_unset(request.split_params_shrink):
            query['splitParams'] = request.split_params_shrink
        if not UtilClient.is_unset(request.user_id):
            query['userId'] = request.user_id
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
            action='SubmitCustomerSplitData',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/customersplit/submit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.SubmitCustomerSplitDataResponse(),
            await self.execute_async(params, req, runtime)
        )

    def submit_customer_split_data(
        self,
        request: dingtalkdvi__1__0_models.SubmitCustomerSplitDataRequest,
    ) -> dingtalkdvi__1__0_models.SubmitCustomerSplitDataResponse:
        """
        @summary 提交切客数据
        
        @param request: SubmitCustomerSplitDataRequest
        @return: SubmitCustomerSplitDataResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.SubmitCustomerSplitDataHeaders()
        return self.submit_customer_split_data_with_options(request, headers, runtime)

    async def submit_customer_split_data_async(
        self,
        request: dingtalkdvi__1__0_models.SubmitCustomerSplitDataRequest,
    ) -> dingtalkdvi__1__0_models.SubmitCustomerSplitDataResponse:
        """
        @summary 提交切客数据
        
        @param request: SubmitCustomerSplitDataRequest
        @return: SubmitCustomerSplitDataResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.SubmitCustomerSplitDataHeaders()
        return await self.submit_customer_split_data_with_options_async(request, headers, runtime)

    def submit_kanjian_record_with_options(
        self,
        request: dingtalkdvi__1__0_models.SubmitKanjianRecordRequest,
        headers: dingtalkdvi__1__0_models.SubmitKanjianRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.SubmitKanjianRecordResponse:
        """
        @summary 提交视频创建看鉴记录并触发AI分析
        
        @param request: SubmitKanjianRecordRequest
        @param headers: SubmitKanjianRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SubmitKanjianRecordResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_id):
            body['bizId'] = request.biz_id
        if not UtilClient.is_unset(request.main_task_id):
            body['mainTaskId'] = request.main_task_id
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.start_time):
            body['startTime'] = request.start_time
        if not UtilClient.is_unset(request.title):
            body['title'] = request.title
        if not UtilClient.is_unset(request.video_url):
            body['videoUrl'] = request.video_url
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
            action='SubmitKanjianRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/submit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.SubmitKanjianRecordResponse(),
            self.execute(params, req, runtime)
        )

    async def submit_kanjian_record_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.SubmitKanjianRecordRequest,
        headers: dingtalkdvi__1__0_models.SubmitKanjianRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.SubmitKanjianRecordResponse:
        """
        @summary 提交视频创建看鉴记录并触发AI分析
        
        @param request: SubmitKanjianRecordRequest
        @param headers: SubmitKanjianRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SubmitKanjianRecordResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.biz_id):
            body['bizId'] = request.biz_id
        if not UtilClient.is_unset(request.main_task_id):
            body['mainTaskId'] = request.main_task_id
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.start_time):
            body['startTime'] = request.start_time
        if not UtilClient.is_unset(request.title):
            body['title'] = request.title
        if not UtilClient.is_unset(request.video_url):
            body['videoUrl'] = request.video_url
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
            action='SubmitKanjianRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/records/submit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.SubmitKanjianRecordResponse(),
            await self.execute_async(params, req, runtime)
        )

    def submit_kanjian_record(
        self,
        request: dingtalkdvi__1__0_models.SubmitKanjianRecordRequest,
    ) -> dingtalkdvi__1__0_models.SubmitKanjianRecordResponse:
        """
        @summary 提交视频创建看鉴记录并触发AI分析
        
        @param request: SubmitKanjianRecordRequest
        @return: SubmitKanjianRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.SubmitKanjianRecordHeaders()
        return self.submit_kanjian_record_with_options(request, headers, runtime)

    async def submit_kanjian_record_async(
        self,
        request: dingtalkdvi__1__0_models.SubmitKanjianRecordRequest,
    ) -> dingtalkdvi__1__0_models.SubmitKanjianRecordResponse:
        """
        @summary 提交视频创建看鉴记录并触发AI分析
        
        @param request: SubmitKanjianRecordRequest
        @return: SubmitKanjianRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.SubmitKanjianRecordHeaders()
        return await self.submit_kanjian_record_with_options_async(request, headers, runtime)

    def update_device_binding_with_options(
        self,
        request: dingtalkdvi__1__0_models.UpdateDeviceBindingRequest,
        headers: dingtalkdvi__1__0_models.UpdateDeviceBindingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateDeviceBindingResponse:
        """
        @summary 更新设备绑定关系
        
        @param request: UpdateDeviceBindingRequest
        @param headers: UpdateDeviceBindingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateDeviceBindingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.action):
            body['action'] = request.action
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
        if not UtilClient.is_unset(request.team_code):
            body['teamCode'] = request.team_code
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
            action='UpdateDeviceBinding',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/binding/update',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateDeviceBindingResponse(),
            self.execute(params, req, runtime)
        )

    async def update_device_binding_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateDeviceBindingRequest,
        headers: dingtalkdvi__1__0_models.UpdateDeviceBindingHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateDeviceBindingResponse:
        """
        @summary 更新设备绑定关系
        
        @param request: UpdateDeviceBindingRequest
        @param headers: UpdateDeviceBindingHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateDeviceBindingResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.action):
            body['action'] = request.action
        if not UtilClient.is_unset(request.sn):
            body['sn'] = request.sn
        if not UtilClient.is_unset(request.team_code):
            body['teamCode'] = request.team_code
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
            action='UpdateDeviceBinding',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/binding/update',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateDeviceBindingResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_device_binding(
        self,
        request: dingtalkdvi__1__0_models.UpdateDeviceBindingRequest,
    ) -> dingtalkdvi__1__0_models.UpdateDeviceBindingResponse:
        """
        @summary 更新设备绑定关系
        
        @param request: UpdateDeviceBindingRequest
        @return: UpdateDeviceBindingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateDeviceBindingHeaders()
        return self.update_device_binding_with_options(request, headers, runtime)

    async def update_device_binding_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateDeviceBindingRequest,
    ) -> dingtalkdvi__1__0_models.UpdateDeviceBindingResponse:
        """
        @summary 更新设备绑定关系
        
        @param request: UpdateDeviceBindingRequest
        @return: UpdateDeviceBindingResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateDeviceBindingHeaders()
        return await self.update_device_binding_with_options_async(request, headers, runtime)

    def update_kanjian_task_with_options(
        self,
        request: dingtalkdvi__1__0_models.UpdateKanjianTaskRequest,
        headers: dingtalkdvi__1__0_models.UpdateKanjianTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateKanjianTaskResponse:
        """
        @summary 更新看鉴主任务
        
        @param request: UpdateKanjianTaskRequest
        @param headers: UpdateKanjianTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateKanjianTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.admin_user_ids):
            body['adminUserIds'] = request.admin_user_ids
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.executor_user_ids):
            body['executorUserIds'] = request.executor_user_ids
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.report_content):
            body['reportContent'] = request.report_content
        if not UtilClient.is_unset(request.report_fields):
            body['reportFields'] = request.report_fields
        if not UtilClient.is_unset(request.sub_tasks):
            body['subTasks'] = request.sub_tasks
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
            action='UpdateKanjianTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks',
            method='PATCH',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateKanjianTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def update_kanjian_task_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateKanjianTaskRequest,
        headers: dingtalkdvi__1__0_models.UpdateKanjianTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateKanjianTaskResponse:
        """
        @summary 更新看鉴主任务
        
        @param request: UpdateKanjianTaskRequest
        @param headers: UpdateKanjianTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateKanjianTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.admin_user_ids):
            body['adminUserIds'] = request.admin_user_ids
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.executor_user_ids):
            body['executorUserIds'] = request.executor_user_ids
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.operator_user_id):
            body['operatorUserId'] = request.operator_user_id
        if not UtilClient.is_unset(request.report_content):
            body['reportContent'] = request.report_content
        if not UtilClient.is_unset(request.report_fields):
            body['reportFields'] = request.report_fields
        if not UtilClient.is_unset(request.sub_tasks):
            body['subTasks'] = request.sub_tasks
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
            action='UpdateKanjianTask',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/bv/kanjian/tasks',
            method='PATCH',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateKanjianTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_kanjian_task(
        self,
        request: dingtalkdvi__1__0_models.UpdateKanjianTaskRequest,
    ) -> dingtalkdvi__1__0_models.UpdateKanjianTaskResponse:
        """
        @summary 更新看鉴主任务
        
        @param request: UpdateKanjianTaskRequest
        @return: UpdateKanjianTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateKanjianTaskHeaders()
        return self.update_kanjian_task_with_options(request, headers, runtime)

    async def update_kanjian_task_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateKanjianTaskRequest,
    ) -> dingtalkdvi__1__0_models.UpdateKanjianTaskResponse:
        """
        @summary 更新看鉴主任务
        
        @param request: UpdateKanjianTaskRequest
        @return: UpdateKanjianTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateKanjianTaskHeaders()
        return await self.update_kanjian_task_with_options_async(request, headers, runtime)

    def update_recording_schedule_with_options(
        self,
        request: dingtalkdvi__1__0_models.UpdateRecordingScheduleRequest,
        headers: dingtalkdvi__1__0_models.UpdateRecordingScheduleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateRecordingScheduleResponse:
        """
        @summary 更新录制计划
        
        @param request: UpdateRecordingScheduleRequest
        @param headers: UpdateRecordingScheduleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateRecordingScheduleResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.end_time):
            body['endTime'] = request.end_time
        if not UtilClient.is_unset(request.start_time):
            body['startTime'] = request.start_time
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
            action='UpdateRecordingSchedule',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/schedules',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateRecordingScheduleResponse(),
            self.execute(params, req, runtime)
        )

    async def update_recording_schedule_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateRecordingScheduleRequest,
        headers: dingtalkdvi__1__0_models.UpdateRecordingScheduleHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateRecordingScheduleResponse:
        """
        @summary 更新录制计划
        
        @param request: UpdateRecordingScheduleRequest
        @param headers: UpdateRecordingScheduleHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateRecordingScheduleResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.end_time):
            body['endTime'] = request.end_time
        if not UtilClient.is_unset(request.start_time):
            body['startTime'] = request.start_time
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
            action='UpdateRecordingSchedule',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/devices/recording/schedules',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateRecordingScheduleResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_recording_schedule(
        self,
        request: dingtalkdvi__1__0_models.UpdateRecordingScheduleRequest,
    ) -> dingtalkdvi__1__0_models.UpdateRecordingScheduleResponse:
        """
        @summary 更新录制计划
        
        @param request: UpdateRecordingScheduleRequest
        @return: UpdateRecordingScheduleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateRecordingScheduleHeaders()
        return self.update_recording_schedule_with_options(request, headers, runtime)

    async def update_recording_schedule_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateRecordingScheduleRequest,
    ) -> dingtalkdvi__1__0_models.UpdateRecordingScheduleResponse:
        """
        @summary 更新录制计划
        
        @param request: UpdateRecordingScheduleRequest
        @return: UpdateRecordingScheduleResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateRecordingScheduleHeaders()
        return await self.update_recording_schedule_with_options_async(request, headers, runtime)

    def update_service_record_with_options(
        self,
        request: dingtalkdvi__1__0_models.UpdateServiceRecordRequest,
        headers: dingtalkdvi__1__0_models.UpdateServiceRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateServiceRecordResponse:
        """
        @summary 修改服务记录
        
        @param request: UpdateServiceRecordRequest
        @param headers: UpdateServiceRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateServiceRecordResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.record_id):
            body['recordId'] = request.record_id
        if not UtilClient.is_unset(request.scene_code):
            body['sceneCode'] = request.scene_code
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
            action='UpdateServiceRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-records/update',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateServiceRecordResponse(),
            self.execute(params, req, runtime)
        )

    async def update_service_record_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateServiceRecordRequest,
        headers: dingtalkdvi__1__0_models.UpdateServiceRecordHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateServiceRecordResponse:
        """
        @summary 修改服务记录
        
        @param request: UpdateServiceRecordRequest
        @param headers: UpdateServiceRecordHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateServiceRecordResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.record_id):
            body['recordId'] = request.record_id
        if not UtilClient.is_unset(request.scene_code):
            body['sceneCode'] = request.scene_code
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
            action='UpdateServiceRecord',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service-records/update',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateServiceRecordResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_service_record(
        self,
        request: dingtalkdvi__1__0_models.UpdateServiceRecordRequest,
    ) -> dingtalkdvi__1__0_models.UpdateServiceRecordResponse:
        """
        @summary 修改服务记录
        
        @param request: UpdateServiceRecordRequest
        @return: UpdateServiceRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateServiceRecordHeaders()
        return self.update_service_record_with_options(request, headers, runtime)

    async def update_service_record_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateServiceRecordRequest,
    ) -> dingtalkdvi__1__0_models.UpdateServiceRecordResponse:
        """
        @summary 修改服务记录
        
        @param request: UpdateServiceRecordRequest
        @return: UpdateServiceRecordResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateServiceRecordHeaders()
        return await self.update_service_record_with_options_async(request, headers, runtime)

    def update_service_record_restrict_with_options(
        self,
        tmp_req: dingtalkdvi__1__0_models.UpdateServiceRecordRestrictRequest,
        headers: dingtalkdvi__1__0_models.UpdateServiceRecordRestrictHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateServiceRecordRestrictResponse:
        """
        @summary 批量更新服务记录约束规则
        
        @param tmp_req: UpdateServiceRecordRestrictRequest
        @param headers: UpdateServiceRecordRestrictHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateServiceRecordRestrictResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.UpdateServiceRecordRestrictShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.record_ids):
            request.record_ids_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.record_ids, 'recordIds', 'json')
        query = {}
        if not UtilClient.is_unset(request.action):
            query['action'] = request.action
        if not UtilClient.is_unset(request.record_ids_shrink):
            query['recordIds'] = request.record_ids_shrink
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
            action='UpdateServiceRecordRestrict',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/batch-update-restrict',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateServiceRecordRestrictResponse(),
            self.execute(params, req, runtime)
        )

    async def update_service_record_restrict_with_options_async(
        self,
        tmp_req: dingtalkdvi__1__0_models.UpdateServiceRecordRestrictRequest,
        headers: dingtalkdvi__1__0_models.UpdateServiceRecordRestrictHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateServiceRecordRestrictResponse:
        """
        @summary 批量更新服务记录约束规则
        
        @param tmp_req: UpdateServiceRecordRestrictRequest
        @param headers: UpdateServiceRecordRestrictHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateServiceRecordRestrictResponse
        """
        UtilClient.validate_model(tmp_req)
        request = dingtalkdvi__1__0_models.UpdateServiceRecordRestrictShrinkRequest()
        OpenApiUtilClient.convert(tmp_req, request)
        if not UtilClient.is_unset(tmp_req.record_ids):
            request.record_ids_shrink = OpenApiUtilClient.array_to_string_with_specified_style(tmp_req.record_ids, 'recordIds', 'json')
        query = {}
        if not UtilClient.is_unset(request.action):
            query['action'] = request.action
        if not UtilClient.is_unset(request.record_ids_shrink):
            query['recordIds'] = request.record_ids_shrink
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
            action='UpdateServiceRecordRestrict',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/batch-update-restrict',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateServiceRecordRestrictResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_service_record_restrict(
        self,
        request: dingtalkdvi__1__0_models.UpdateServiceRecordRestrictRequest,
    ) -> dingtalkdvi__1__0_models.UpdateServiceRecordRestrictResponse:
        """
        @summary 批量更新服务记录约束规则
        
        @param request: UpdateServiceRecordRestrictRequest
        @return: UpdateServiceRecordRestrictResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateServiceRecordRestrictHeaders()
        return self.update_service_record_restrict_with_options(request, headers, runtime)

    async def update_service_record_restrict_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateServiceRecordRestrictRequest,
    ) -> dingtalkdvi__1__0_models.UpdateServiceRecordRestrictResponse:
        """
        @summary 批量更新服务记录约束规则
        
        @param request: UpdateServiceRecordRestrictRequest
        @return: UpdateServiceRecordRestrictResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateServiceRecordRestrictHeaders()
        return await self.update_service_record_restrict_with_options_async(request, headers, runtime)

    def update_team_with_options(
        self,
        request: dingtalkdvi__1__0_models.UpdateTeamRequest,
        headers: dingtalkdvi__1__0_models.UpdateTeamHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateTeamResponse:
        """
        @summary 修改团队
        
        @param request: UpdateTeamRequest
        @param headers: UpdateTeamHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateTeamResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.dialect_code):
            body['dialectCode'] = request.dialect_code
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.parent_team_code):
            body['parentTeamCode'] = request.parent_team_code
        if not UtilClient.is_unset(request.scene_codes):
            body['sceneCodes'] = request.scene_codes
        if not UtilClient.is_unset(request.team_code):
            body['teamCode'] = request.team_code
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
            action='UpdateTeam',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateTeamResponse(),
            self.execute(params, req, runtime)
        )

    async def update_team_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateTeamRequest,
        headers: dingtalkdvi__1__0_models.UpdateTeamHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.UpdateTeamResponse:
        """
        @summary 修改团队
        
        @param request: UpdateTeamRequest
        @param headers: UpdateTeamHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateTeamResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.dialect_code):
            body['dialectCode'] = request.dialect_code
        if not UtilClient.is_unset(request.name):
            body['name'] = request.name
        if not UtilClient.is_unset(request.parent_team_code):
            body['parentTeamCode'] = request.parent_team_code
        if not UtilClient.is_unset(request.scene_codes):
            body['sceneCodes'] = request.scene_codes
        if not UtilClient.is_unset(request.team_code):
            body['teamCode'] = request.team_code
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
            action='UpdateTeam',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/teams',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.UpdateTeamResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_team(
        self,
        request: dingtalkdvi__1__0_models.UpdateTeamRequest,
    ) -> dingtalkdvi__1__0_models.UpdateTeamResponse:
        """
        @summary 修改团队
        
        @param request: UpdateTeamRequest
        @return: UpdateTeamResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateTeamHeaders()
        return self.update_team_with_options(request, headers, runtime)

    async def update_team_async(
        self,
        request: dingtalkdvi__1__0_models.UpdateTeamRequest,
    ) -> dingtalkdvi__1__0_models.UpdateTeamResponse:
        """
        @summary 修改团队
        
        @param request: UpdateTeamRequest
        @return: UpdateTeamResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.UpdateTeamHeaders()
        return await self.update_team_with_options_async(request, headers, runtime)

    def video_customer_split_with_options(
        self,
        request: dingtalkdvi__1__0_models.VideoCustomerSplitRequest,
        headers: dingtalkdvi__1__0_models.VideoCustomerSplitHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.VideoCustomerSplitResponse:
        """
        @summary asr离线任务
        
        @param request: VideoCustomerSplitRequest
        @param headers: VideoCustomerSplitHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: VideoCustomerSplitResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.customer):
            body['customer'] = request.customer
        if not UtilClient.is_unset(request.segment_id):
            body['segmentId'] = request.segment_id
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
            action='VideoCustomerSplit',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/audiosplit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.VideoCustomerSplitResponse(),
            self.execute(params, req, runtime)
        )

    async def video_customer_split_with_options_async(
        self,
        request: dingtalkdvi__1__0_models.VideoCustomerSplitRequest,
        headers: dingtalkdvi__1__0_models.VideoCustomerSplitHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalkdvi__1__0_models.VideoCustomerSplitResponse:
        """
        @summary asr离线任务
        
        @param request: VideoCustomerSplitRequest
        @param headers: VideoCustomerSplitHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: VideoCustomerSplitResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.customer):
            body['customer'] = request.customer
        if not UtilClient.is_unset(request.segment_id):
            body['segmentId'] = request.segment_id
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
            action='VideoCustomerSplit',
            version='dvi_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/dvi/service/audiosplit',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalkdvi__1__0_models.VideoCustomerSplitResponse(),
            await self.execute_async(params, req, runtime)
        )

    def video_customer_split(
        self,
        request: dingtalkdvi__1__0_models.VideoCustomerSplitRequest,
    ) -> dingtalkdvi__1__0_models.VideoCustomerSplitResponse:
        """
        @summary asr离线任务
        
        @param request: VideoCustomerSplitRequest
        @return: VideoCustomerSplitResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.VideoCustomerSplitHeaders()
        return self.video_customer_split_with_options(request, headers, runtime)

    async def video_customer_split_async(
        self,
        request: dingtalkdvi__1__0_models.VideoCustomerSplitRequest,
    ) -> dingtalkdvi__1__0_models.VideoCustomerSplitResponse:
        """
        @summary asr离线任务
        
        @param request: VideoCustomerSplitRequest
        @return: VideoCustomerSplitResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalkdvi__1__0_models.VideoCustomerSplitHeaders()
        return await self.video_customer_split_with_options_async(request, headers, runtime)
