# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from Tea.model import TeaModel
from typing import Dict, List, Any


class ResultUserDeviceStatusMapValueStatus(TeaModel):
    def __init__(
        self,
        value: str = None,
    ):
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class ResultUserDeviceStatusMapValue(TeaModel):
    def __init__(
        self,
        sn: str = None,
        status: ResultUserDeviceStatusMapValueStatus = None,
    ):
        self.sn = sn
        self.status = status

    def validate(self):
        if self.status:
            self.status.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.sn is not None:
            result['sn'] = self.sn
        if self.status is not None:
            result['status'] = self.status.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('status') is not None:
            temp_model = ResultUserDeviceStatusMapValueStatus()
            self.status = temp_model.from_map(m['status'])
        return self


class BatchQueryA1IndustryDeviceBindingHeaders(TeaModel):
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


class BatchQueryA1IndustryDeviceBindingRequest(TeaModel):
    def __init__(
        self,
        sn_list: List[str] = None,
    ):
        # This parameter is required.
        self.sn_list = sn_list

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.sn_list is not None:
            result['snList'] = self.sn_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('snList') is not None:
            self.sn_list = m.get('snList')
        return self


class BatchQueryA1IndustryDeviceBindingResponseBodyResultResults(TeaModel):
    def __init__(
        self,
        bind_timestamp: int = None,
        binding_status: str = None,
        error_code: int = None,
        error_message: str = None,
        sn: str = None,
        success: bool = None,
        union_id: str = None,
    ):
        self.bind_timestamp = bind_timestamp
        self.binding_status = binding_status
        self.error_code = error_code
        self.error_message = error_message
        self.sn = sn
        self.success = success
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bind_timestamp is not None:
            result['bindTimestamp'] = self.bind_timestamp
        if self.binding_status is not None:
            result['bindingStatus'] = self.binding_status
        if self.error_code is not None:
            result['errorCode'] = self.error_code
        if self.error_message is not None:
            result['errorMessage'] = self.error_message
        if self.sn is not None:
            result['sn'] = self.sn
        if self.success is not None:
            result['success'] = self.success
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindTimestamp') is not None:
            self.bind_timestamp = m.get('bindTimestamp')
        if m.get('bindingStatus') is not None:
            self.binding_status = m.get('bindingStatus')
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')
        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class BatchQueryA1IndustryDeviceBindingResponseBodyResult(TeaModel):
    def __init__(
        self,
        partial_success: bool = None,
        results: List[BatchQueryA1IndustryDeviceBindingResponseBodyResultResults] = None,
    ):
        self.partial_success = partial_success
        self.results = results

    def validate(self):
        if self.results:
            for k in self.results:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.partial_success is not None:
            result['partialSuccess'] = self.partial_success
        result['results'] = []
        if self.results is not None:
            for k in self.results:
                result['results'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('partialSuccess') is not None:
            self.partial_success = m.get('partialSuccess')
        self.results = []
        if m.get('results') is not None:
            for k in m.get('results'):
                temp_model = BatchQueryA1IndustryDeviceBindingResponseBodyResultResults()
                self.results.append(temp_model.from_map(k))
        return self


class BatchQueryA1IndustryDeviceBindingResponseBody(TeaModel):
    def __init__(
        self,
        result: BatchQueryA1IndustryDeviceBindingResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = BatchQueryA1IndustryDeviceBindingResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class BatchQueryA1IndustryDeviceBindingResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: BatchQueryA1IndustryDeviceBindingResponseBody = None,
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
            temp_model = BatchQueryA1IndustryDeviceBindingResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class BatchQueryUserDeviceStatusHeaders(TeaModel):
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


class BatchQueryUserDeviceStatusRequest(TeaModel):
    def __init__(
        self,
        user_id_list: List[str] = None,
    ):
        # This parameter is required.
        self.user_id_list = user_id_list

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.user_id_list is not None:
            result['userIdList'] = self.user_id_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('userIdList') is not None:
            self.user_id_list = m.get('userIdList')
        return self


class BatchQueryUserDeviceStatusResponseBodyResult(TeaModel):
    def __init__(
        self,
        user_device_status_map: Dict[str, List[ResultUserDeviceStatusMapValue]] = None,
    ):
        self.user_device_status_map = user_device_status_map

    def validate(self):
        if self.user_device_status_map:
            for v in self.user_device_status_map.values():
                for k1 in v:
                    if k1:
                        k1.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['userDeviceStatusMap'] = {}
        if self.user_device_status_map is not None:
            for k, v in self.user_device_status_map.items():
                l1 = []
                for k1 in v:
                    l1.append(k1.to_map() if k1 else None)
                result['userDeviceStatusMap'][k] = l1
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.user_device_status_map = {}
        if m.get('userDeviceStatusMap') is not None:
            for k, v in m.get('userDeviceStatusMap').items():
                l1 = []
                for k1 in v:
                    temp_model = ResultUserDeviceStatusMapValue()
                    l1.append(temp_model.from_map(k1))
                self.user_device_status_map['k'] = l1
        return self


class BatchQueryUserDeviceStatusResponseBody(TeaModel):
    def __init__(
        self,
        result: BatchQueryUserDeviceStatusResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = BatchQueryUserDeviceStatusResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class BatchQueryUserDeviceStatusResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: BatchQueryUserDeviceStatusResponseBody = None,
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
            temp_model = BatchQueryUserDeviceStatusResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class BatchUpdateDeviceCutCustomerSwitchHeaders(TeaModel):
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


class BatchUpdateDeviceCutCustomerSwitchRequest(TeaModel):
    def __init__(
        self,
        enabled: bool = None,
        sn_list: List[str] = None,
    ):
        self.enabled = enabled
        self.sn_list = sn_list

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.sn_list is not None:
            result['snList'] = self.sn_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('snList') is not None:
            self.sn_list = m.get('snList')
        return self


class BatchUpdateDeviceCutCustomerSwitchShrinkRequest(TeaModel):
    def __init__(
        self,
        enabled: bool = None,
        sn_list_shrink: str = None,
    ):
        self.enabled = enabled
        self.sn_list_shrink = sn_list_shrink

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.enabled is not None:
            result['enabled'] = self.enabled
        if self.sn_list_shrink is not None:
            result['snList'] = self.sn_list_shrink
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')
        if m.get('snList') is not None:
            self.sn_list_shrink = m.get('snList')
        return self


class BatchUpdateDeviceCutCustomerSwitchResponseBody(TeaModel):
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


class BatchUpdateDeviceCutCustomerSwitchResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: BatchUpdateDeviceCutCustomerSwitchResponseBody = None,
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
            temp_model = BatchUpdateDeviceCutCustomerSwitchResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class BindKanjianRecordTaskHeaders(TeaModel):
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


class BindKanjianRecordTaskRequest(TeaModel):
    def __init__(
        self,
        main_task_id: str = None,
        operator_user_id: str = None,
        record_id: str = None,
    ):
        # This parameter is required.
        self.main_task_id = main_task_id
        # This parameter is required.
        self.operator_user_id = operator_user_id
        # This parameter is required.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.main_task_id is not None:
            result['mainTaskId'] = self.main_task_id
        if self.operator_user_id is not None:
            result['operatorUserId'] = self.operator_user_id
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mainTaskId') is not None:
            self.main_task_id = m.get('mainTaskId')
        if m.get('operatorUserId') is not None:
            self.operator_user_id = m.get('operatorUserId')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class BindKanjianRecordTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        execution_id: str = None,
        success: bool = None,
        version_no: str = None,
    ):
        self.execution_id = execution_id
        self.success = success
        self.version_no = version_no

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.execution_id is not None:
            result['executionId'] = self.execution_id
        if self.success is not None:
            result['success'] = self.success
        if self.version_no is not None:
            result['versionNo'] = self.version_no
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('executionId') is not None:
            self.execution_id = m.get('executionId')
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('versionNo') is not None:
            self.version_no = m.get('versionNo')
        return self


class BindKanjianRecordTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: BindKanjianRecordTaskResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = BindKanjianRecordTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class BindKanjianRecordTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: BindKanjianRecordTaskResponseBody = None,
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
            temp_model = BindKanjianRecordTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ControlRecordingHeaders(TeaModel):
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


class ControlRecordingRequest(TeaModel):
    def __init__(
        self,
        action: str = None,
        agree: bool = None,
        out_biz_data: str = None,
        team_code: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.action = action
        # This parameter is required.
        self.agree = agree
        self.out_biz_data = out_biz_data
        self.team_code = team_code
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.action is not None:
            result['action'] = self.action
        if self.agree is not None:
            result['agree'] = self.agree
        if self.out_biz_data is not None:
            result['outBizData'] = self.out_biz_data
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('agree') is not None:
            self.agree = m.get('agree')
        if m.get('outBizData') is not None:
            self.out_biz_data = m.get('outBizData')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class ControlRecordingResponseBody(TeaModel):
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


class ControlRecordingResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ControlRecordingResponseBody = None,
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
            temp_model = ControlRecordingResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateAsrTranscriptionHeaders(TeaModel):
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


class CreateAsrTranscriptionRequest(TeaModel):
    def __init__(
        self,
        biz_key: str = None,
        phrases: List[str] = None,
        url: str = None,
    ):
        self.biz_key = biz_key
        self.phrases = phrases
        # This parameter is required.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_key is not None:
            result['bizKey'] = self.biz_key
        if self.phrases is not None:
            result['phrases'] = self.phrases
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizKey') is not None:
            self.biz_key = m.get('bizKey')
        if m.get('phrases') is not None:
            self.phrases = m.get('phrases')
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class CreateAsrTranscriptionResponseBodyResult(TeaModel):
    def __init__(
        self,
        task_id: str = None,
    ):
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class CreateAsrTranscriptionResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateAsrTranscriptionResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateAsrTranscriptionResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class CreateAsrTranscriptionResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateAsrTranscriptionResponseBody = None,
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
            temp_model = CreateAsrTranscriptionResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateKanjianTaskHeaders(TeaModel):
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


class CreateKanjianTaskRequestReportFieldsOptions(TeaModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
    ):
        self.description = description
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.description is not None:
            result['description'] = self.description
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class CreateKanjianTaskRequestReportFields(TeaModel):
    def __init__(
        self,
        id: str = None,
        label: str = None,
        list_visible: bool = None,
        options: List[CreateKanjianTaskRequestReportFieldsOptions] = None,
        requirement: str = None,
        type: str = None,
    ):
        self.id = id
        self.label = label
        self.list_visible = list_visible
        self.options = options
        self.requirement = requirement
        self.type = type

    def validate(self):
        if self.options:
            for k in self.options:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.id is not None:
            result['id'] = self.id
        if self.label is not None:
            result['label'] = self.label
        if self.list_visible is not None:
            result['listVisible'] = self.list_visible
        result['options'] = []
        if self.options is not None:
            for k in self.options:
                result['options'].append(k.to_map() if k else None)
        if self.requirement is not None:
            result['requirement'] = self.requirement
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('label') is not None:
            self.label = m.get('label')
        if m.get('listVisible') is not None:
            self.list_visible = m.get('listVisible')
        self.options = []
        if m.get('options') is not None:
            for k in m.get('options'):
                temp_model = CreateKanjianTaskRequestReportFieldsOptions()
                self.options.append(temp_model.from_map(k))
        if m.get('requirement') is not None:
            self.requirement = m.get('requirement')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class CreateKanjianTaskRequestSubTasks(TeaModel):
    def __init__(
        self,
        instruction: str = None,
        name: str = None,
        task_id: str = None,
    ):
        self.instruction = instruction
        self.name = name
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.instruction is not None:
            result['instruction'] = self.instruction
        if self.name is not None:
            result['name'] = self.name
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instruction') is not None:
            self.instruction = m.get('instruction')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class CreateKanjianTaskRequest(TeaModel):
    def __init__(
        self,
        admin_user_ids: List[str] = None,
        description: str = None,
        executor_user_ids: List[str] = None,
        name: str = None,
        operator_user_id: str = None,
        report_content: str = None,
        report_fields: List[CreateKanjianTaskRequestReportFields] = None,
        sub_tasks: List[CreateKanjianTaskRequestSubTasks] = None,
    ):
        # This parameter is required.
        self.admin_user_ids = admin_user_ids
        # This parameter is required.
        self.description = description
        # This parameter is required.
        self.executor_user_ids = executor_user_ids
        # This parameter is required.
        self.name = name
        # This parameter is required.
        self.operator_user_id = operator_user_id
        self.report_content = report_content
        self.report_fields = report_fields
        self.sub_tasks = sub_tasks

    def validate(self):
        if self.report_fields:
            for k in self.report_fields:
                if k:
                    k.validate()
        if self.sub_tasks:
            for k in self.sub_tasks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.admin_user_ids is not None:
            result['adminUserIds'] = self.admin_user_ids
        if self.description is not None:
            result['description'] = self.description
        if self.executor_user_ids is not None:
            result['executorUserIds'] = self.executor_user_ids
        if self.name is not None:
            result['name'] = self.name
        if self.operator_user_id is not None:
            result['operatorUserId'] = self.operator_user_id
        if self.report_content is not None:
            result['reportContent'] = self.report_content
        result['reportFields'] = []
        if self.report_fields is not None:
            for k in self.report_fields:
                result['reportFields'].append(k.to_map() if k else None)
        result['subTasks'] = []
        if self.sub_tasks is not None:
            for k in self.sub_tasks:
                result['subTasks'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adminUserIds') is not None:
            self.admin_user_ids = m.get('adminUserIds')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('executorUserIds') is not None:
            self.executor_user_ids = m.get('executorUserIds')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('operatorUserId') is not None:
            self.operator_user_id = m.get('operatorUserId')
        if m.get('reportContent') is not None:
            self.report_content = m.get('reportContent')
        self.report_fields = []
        if m.get('reportFields') is not None:
            for k in m.get('reportFields'):
                temp_model = CreateKanjianTaskRequestReportFields()
                self.report_fields.append(temp_model.from_map(k))
        self.sub_tasks = []
        if m.get('subTasks') is not None:
            for k in m.get('subTasks'):
                temp_model = CreateKanjianTaskRequestSubTasks()
                self.sub_tasks.append(temp_model.from_map(k))
        return self


class CreateKanjianTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        task_id: str = None,
    ):
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class CreateKanjianTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateKanjianTaskResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateKanjianTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class CreateKanjianTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateKanjianTaskResponseBody = None,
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
            temp_model = CreateKanjianTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateRecordingScheduleHeaders(TeaModel):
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


class CreateRecordingScheduleRequestSchedules(TeaModel):
    def __init__(
        self,
        business_order: str = None,
        end_time: int = None,
        start_time: int = None,
    ):
        # This parameter is required.
        self.business_order = business_order
        # This parameter is required.
        self.end_time = end_time
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.business_order is not None:
            result['businessOrder'] = self.business_order
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('businessOrder') is not None:
            self.business_order = m.get('businessOrder')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        return self


class CreateRecordingScheduleRequest(TeaModel):
    def __init__(
        self,
        schedules: List[CreateRecordingScheduleRequestSchedules] = None,
        sn: str = None,
    ):
        # This parameter is required.
        self.schedules = schedules
        # This parameter is required.
        self.sn = sn

    def validate(self):
        if self.schedules:
            for k in self.schedules:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['schedules'] = []
        if self.schedules is not None:
            for k in self.schedules:
                result['schedules'].append(k.to_map() if k else None)
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.schedules = []
        if m.get('schedules') is not None:
            for k in m.get('schedules'):
                temp_model = CreateRecordingScheduleRequestSchedules()
                self.schedules.append(temp_model.from_map(k))
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class CreateRecordingScheduleResponseBodyResult(TeaModel):
    def __init__(
        self,
        business_order: str = None,
        end_time: int = None,
        start_time: int = None,
        task_id: str = None,
    ):
        self.business_order = business_order
        self.end_time = end_time
        self.start_time = start_time
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.business_order is not None:
            result['businessOrder'] = self.business_order
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('businessOrder') is not None:
            self.business_order = m.get('businessOrder')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class CreateRecordingScheduleResponseBody(TeaModel):
    def __init__(
        self,
        result: List[CreateRecordingScheduleResponseBodyResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = CreateRecordingScheduleResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        return self


class CreateRecordingScheduleResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateRecordingScheduleResponseBody = None,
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
            temp_model = CreateRecordingScheduleResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class CreateTeamHeaders(TeaModel):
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


class CreateTeamRequest(TeaModel):
    def __init__(
        self,
        admin_user_ids: List[str] = None,
        dialect_code: str = None,
        name: str = None,
        parent_team_code: str = None,
        scene_codes: List[str] = None,
        solution_code: str = None,
        user_ids: List[str] = None,
    ):
        self.admin_user_ids = admin_user_ids
        self.dialect_code = dialect_code
        # This parameter is required.
        self.name = name
        self.parent_team_code = parent_team_code
        # This parameter is required.
        self.scene_codes = scene_codes
        # This parameter is required.
        self.solution_code = solution_code
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.admin_user_ids is not None:
            result['adminUserIds'] = self.admin_user_ids
        if self.dialect_code is not None:
            result['dialectCode'] = self.dialect_code
        if self.name is not None:
            result['name'] = self.name
        if self.parent_team_code is not None:
            result['parentTeamCode'] = self.parent_team_code
        if self.scene_codes is not None:
            result['sceneCodes'] = self.scene_codes
        if self.solution_code is not None:
            result['solutionCode'] = self.solution_code
        if self.user_ids is not None:
            result['userIds'] = self.user_ids
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adminUserIds') is not None:
            self.admin_user_ids = m.get('adminUserIds')
        if m.get('dialectCode') is not None:
            self.dialect_code = m.get('dialectCode')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('parentTeamCode') is not None:
            self.parent_team_code = m.get('parentTeamCode')
        if m.get('sceneCodes') is not None:
            self.scene_codes = m.get('sceneCodes')
        if m.get('solutionCode') is not None:
            self.solution_code = m.get('solutionCode')
        if m.get('userIds') is not None:
            self.user_ids = m.get('userIds')
        return self


class CreateTeamResponseBodyResult(TeaModel):
    def __init__(
        self,
        name: str = None,
        team_code: str = None,
    ):
        self.name = name
        self.team_code = team_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        return self


class CreateTeamResponseBody(TeaModel):
    def __init__(
        self,
        result: CreateTeamResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = CreateTeamResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class CreateTeamResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: CreateTeamResponseBody = None,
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
            temp_model = CreateTeamResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class DeleteKanjianTaskHeaders(TeaModel):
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


class DeleteKanjianTaskRequest(TeaModel):
    def __init__(
        self,
        operator_user_id: str = None,
        task_id: str = None,
    ):
        # This parameter is required.
        self.operator_user_id = operator_user_id
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.operator_user_id is not None:
            result['operatorUserId'] = self.operator_user_id
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('operatorUserId') is not None:
            self.operator_user_id = m.get('operatorUserId')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class DeleteKanjianTaskResponseBodyResult(TeaModel):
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


class DeleteKanjianTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: DeleteKanjianTaskResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = DeleteKanjianTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class DeleteKanjianTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: DeleteKanjianTaskResponseBody = None,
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
            temp_model = DeleteKanjianTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class DeleteRecordingScheduleHeaders(TeaModel):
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


class DeleteRecordingScheduleRequest(TeaModel):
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


class DeleteRecordingScheduleResponseBody(TeaModel):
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


class DeleteRecordingScheduleResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: DeleteRecordingScheduleResponseBody = None,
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
            temp_model = DeleteRecordingScheduleResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetA1DeviceBindingHeaders(TeaModel):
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


class GetA1DeviceBindingRequest(TeaModel):
    def __init__(
        self,
        sn: str = None,
    ):
        # This parameter is required.
        self.sn = sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class GetA1DeviceBindingResponseBodyResultBinding(TeaModel):
    def __init__(
        self,
        bind_timestamp: int = None,
        binding_status: str = None,
        sn: str = None,
        union_id: str = None,
    ):
        self.bind_timestamp = bind_timestamp
        self.binding_status = binding_status
        self.sn = sn
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bind_timestamp is not None:
            result['bindTimestamp'] = self.bind_timestamp
        if self.binding_status is not None:
            result['bindingStatus'] = self.binding_status
        if self.sn is not None:
            result['sn'] = self.sn
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindTimestamp') is not None:
            self.bind_timestamp = m.get('bindTimestamp')
        if m.get('bindingStatus') is not None:
            self.binding_status = m.get('bindingStatus')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class GetA1DeviceBindingResponseBodyResult(TeaModel):
    def __init__(
        self,
        binding: GetA1DeviceBindingResponseBodyResultBinding = None,
    ):
        self.binding = binding

    def validate(self):
        if self.binding:
            self.binding.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.binding is not None:
            result['binding'] = self.binding.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('binding') is not None:
            temp_model = GetA1DeviceBindingResponseBodyResultBinding()
            self.binding = temp_model.from_map(m['binding'])
        return self


class GetA1DeviceBindingResponseBody(TeaModel):
    def __init__(
        self,
        result: GetA1DeviceBindingResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetA1DeviceBindingResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetA1DeviceBindingResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetA1DeviceBindingResponseBody = None,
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
            temp_model = GetA1DeviceBindingResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetA1DeviceDetailHeaders(TeaModel):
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


class GetA1DeviceDetailRequest(TeaModel):
    def __init__(
        self,
        sn: str = None,
    ):
        # This parameter is required.
        self.sn = sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class GetA1DeviceDetailResponseBodyResultDevice(TeaModel):
    def __init__(
        self,
        bind_timestamp: int = None,
        binding_status: str = None,
        device_model: str = None,
        device_name: str = None,
        sn: str = None,
        union_id: str = None,
    ):
        self.bind_timestamp = bind_timestamp
        self.binding_status = binding_status
        self.device_model = device_model
        self.device_name = device_name
        self.sn = sn
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bind_timestamp is not None:
            result['bindTimestamp'] = self.bind_timestamp
        if self.binding_status is not None:
            result['bindingStatus'] = self.binding_status
        if self.device_model is not None:
            result['deviceModel'] = self.device_model
        if self.device_name is not None:
            result['deviceName'] = self.device_name
        if self.sn is not None:
            result['sn'] = self.sn
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindTimestamp') is not None:
            self.bind_timestamp = m.get('bindTimestamp')
        if m.get('bindingStatus') is not None:
            self.binding_status = m.get('bindingStatus')
        if m.get('deviceModel') is not None:
            self.device_model = m.get('deviceModel')
        if m.get('deviceName') is not None:
            self.device_name = m.get('deviceName')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class GetA1DeviceDetailResponseBodyResult(TeaModel):
    def __init__(
        self,
        device: GetA1DeviceDetailResponseBodyResultDevice = None,
    ):
        self.device = device

    def validate(self):
        if self.device:
            self.device.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device is not None:
            result['device'] = self.device.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('device') is not None:
            temp_model = GetA1DeviceDetailResponseBodyResultDevice()
            self.device = temp_model.from_map(m['device'])
        return self


class GetA1DeviceDetailResponseBody(TeaModel):
    def __init__(
        self,
        result: GetA1DeviceDetailResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetA1DeviceDetailResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetA1DeviceDetailResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetA1DeviceDetailResponseBody = None,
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
            temp_model = GetA1DeviceDetailResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetAsrTranscriptionHeaders(TeaModel):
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


class GetAsrTranscriptionRequest(TeaModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        task_id: str = None,
    ):
        self.max_results = max_results
        self.next_token = next_token
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class GetAsrTranscriptionResponseBodyResultResultInfoParagraphList(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        paragraph: str = None,
        speaker_id: str = None,
        start_time: int = None,
    ):
        self.end_time = end_time
        self.paragraph = paragraph
        self.speaker_id = speaker_id
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.paragraph is not None:
            result['paragraph'] = self.paragraph
        if self.speaker_id is not None:
            result['speakerId'] = self.speaker_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('paragraph') is not None:
            self.paragraph = m.get('paragraph')
        if m.get('speakerId') is not None:
            self.speaker_id = m.get('speakerId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        return self


class GetAsrTranscriptionResponseBodyResultResultInfo(TeaModel):
    def __init__(
        self,
        paragraph_list: List[GetAsrTranscriptionResponseBodyResultResultInfoParagraphList] = None,
    ):
        self.paragraph_list = paragraph_list

    def validate(self):
        if self.paragraph_list:
            for k in self.paragraph_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['paragraphList'] = []
        if self.paragraph_list is not None:
            for k in self.paragraph_list:
                result['paragraphList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.paragraph_list = []
        if m.get('paragraphList') is not None:
            for k in m.get('paragraphList'):
                temp_model = GetAsrTranscriptionResponseBodyResultResultInfoParagraphList()
                self.paragraph_list.append(temp_model.from_map(k))
        return self


class GetAsrTranscriptionResponseBodyResult(TeaModel):
    def __init__(
        self,
        biz_key: str = None,
        next_token: str = None,
        result_info: GetAsrTranscriptionResponseBodyResultResultInfo = None,
        task_id: str = None,
        task_status: str = None,
    ):
        self.biz_key = biz_key
        self.next_token = next_token
        self.result_info = result_info
        self.task_id = task_id
        self.task_status = task_status

    def validate(self):
        if self.result_info:
            self.result_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_key is not None:
            result['bizKey'] = self.biz_key
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.result_info is not None:
            result['resultInfo'] = self.result_info.to_map()
        if self.task_id is not None:
            result['taskId'] = self.task_id
        if self.task_status is not None:
            result['taskStatus'] = self.task_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizKey') is not None:
            self.biz_key = m.get('bizKey')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('resultInfo') is not None:
            temp_model = GetAsrTranscriptionResponseBodyResultResultInfo()
            self.result_info = temp_model.from_map(m['resultInfo'])
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')
        return self


class GetAsrTranscriptionResponseBody(TeaModel):
    def __init__(
        self,
        result: GetAsrTranscriptionResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetAsrTranscriptionResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetAsrTranscriptionResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetAsrTranscriptionResponseBody = None,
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
            temp_model = GetAsrTranscriptionResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetAudioFileDownloadInfoHeaders(TeaModel):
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


class GetAudioFileDownloadInfoRequest(TeaModel):
    def __init__(
        self,
        device_type: str = None,
        file_id: str = None,
    ):
        # This parameter is required.
        self.device_type = device_type
        # This parameter is required.
        self.file_id = file_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_type is not None:
            result['deviceType'] = self.device_type
        if self.file_id is not None:
            result['fileId'] = self.file_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceType') is not None:
            self.device_type = m.get('deviceType')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        return self


class GetAudioFileDownloadInfoResponseBodyResult(TeaModel):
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


class GetAudioFileDownloadInfoResponseBody(TeaModel):
    def __init__(
        self,
        result: GetAudioFileDownloadInfoResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetAudioFileDownloadInfoResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetAudioFileDownloadInfoResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetAudioFileDownloadInfoResponseBody = None,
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
            temp_model = GetAudioFileDownloadInfoResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetAudioFileInfoHeaders(TeaModel):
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


class GetAudioFileInfoRequest(TeaModel):
    def __init__(
        self,
        device_type: str = None,
        file_id: str = None,
    ):
        # This parameter is required.
        self.device_type = device_type
        # This parameter is required.
        self.file_id = file_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_type is not None:
            result['deviceType'] = self.device_type
        if self.file_id is not None:
            result['fileId'] = self.file_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceType') is not None:
            self.device_type = m.get('deviceType')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        return self


class GetAudioFileInfoResponseBodyResult(TeaModel):
    def __init__(
        self,
        attributes: Dict[str, Any] = None,
        create_time: int = None,
        creator_user_id: str = None,
        duration: int = None,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        sn: str = None,
    ):
        self.attributes = attributes
        self.create_time = create_time
        self.creator_user_id = creator_user_id
        self.duration = duration
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.sn = sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.attributes is not None:
            result['attributes'] = self.attributes
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.creator_user_id is not None:
            result['creatorUserId'] = self.creator_user_id
        if self.duration is not None:
            result['duration'] = self.duration
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('creatorUserId') is not None:
            self.creator_user_id = m.get('creatorUserId')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class GetAudioFileInfoResponseBody(TeaModel):
    def __init__(
        self,
        result: GetAudioFileInfoResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetAudioFileInfoResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetAudioFileInfoResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetAudioFileInfoResponseBody = None,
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
            temp_model = GetAudioFileInfoResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetAudioTranscriptHeaders(TeaModel):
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


class GetAudioTranscriptRequest(TeaModel):
    def __init__(
        self,
        user_id: str = None,
    ):
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class GetAudioTranscriptResponseBodyResultSentences(TeaModel):
    def __init__(
        self,
        channel: str = None,
        end_time: int = None,
        start_time: int = None,
        text: str = None,
    ):
        self.channel = channel
        self.end_time = end_time
        self.start_time = start_time
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.channel is not None:
            result['channel'] = self.channel
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.text is not None:
            result['text'] = self.text
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('text') is not None:
            self.text = m.get('text')
        return self


class GetAudioTranscriptResponseBodyResult(TeaModel):
    def __init__(
        self,
        sentences: List[GetAudioTranscriptResponseBodyResultSentences] = None,
        status: str = None,
    ):
        self.sentences = sentences
        self.status = status

    def validate(self):
        if self.sentences:
            for k in self.sentences:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['sentences'] = []
        if self.sentences is not None:
            for k in self.sentences:
                result['sentences'].append(k.to_map() if k else None)
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.sentences = []
        if m.get('sentences') is not None:
            for k in m.get('sentences'):
                temp_model = GetAudioTranscriptResponseBodyResultSentences()
                self.sentences.append(temp_model.from_map(k))
        if m.get('status') is not None:
            self.status = m.get('status')
        return self


class GetAudioTranscriptResponseBody(TeaModel):
    def __init__(
        self,
        result: GetAudioTranscriptResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetAudioTranscriptResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetAudioTranscriptResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetAudioTranscriptResponseBody = None,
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
            temp_model = GetAudioTranscriptResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetCustomerInfoHeaders(TeaModel):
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


class GetCustomerInfoRequest(TeaModel):
    def __init__(
        self,
        customer_id: str = None,
    ):
        # This parameter is required.
        self.customer_id = customer_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.customer_id is not None:
            result['customerId'] = self.customer_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('customerId') is not None:
            self.customer_id = m.get('customerId')
        return self


class GetCustomerInfoResponseBodyResult(TeaModel):
    def __init__(
        self,
        create_at: str = None,
        id: str = None,
        name: str = None,
        owner_user_id: str = None,
        phone: str = None,
        team_code: str = None,
    ):
        self.create_at = create_at
        self.id = id
        self.name = name
        self.owner_user_id = owner_user_id
        self.phone = phone
        self.team_code = team_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.create_at is not None:
            result['createAt'] = self.create_at
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.owner_user_id is not None:
            result['ownerUserId'] = self.owner_user_id
        if self.phone is not None:
            result['phone'] = self.phone
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createAt') is not None:
            self.create_at = m.get('createAt')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('ownerUserId') is not None:
            self.owner_user_id = m.get('ownerUserId')
        if m.get('phone') is not None:
            self.phone = m.get('phone')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        return self


class GetCustomerInfoResponseBody(TeaModel):
    def __init__(
        self,
        result: GetCustomerInfoResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetCustomerInfoResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetCustomerInfoResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetCustomerInfoResponseBody = None,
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
            temp_model = GetCustomerInfoResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetCustomerInsightHeaders(TeaModel):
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


class GetCustomerInsightRequest(TeaModel):
    def __init__(
        self,
        customer_id: str = None,
    ):
        # This parameter is required.
        self.customer_id = customer_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.customer_id is not None:
            result['customerId'] = self.customer_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('customerId') is not None:
            self.customer_id = m.get('customerId')
        return self


class GetCustomerInsightResponseBodyResultIntention(TeaModel):
    def __init__(
        self,
        description: str = None,
        intention: str = None,
    ):
        self.description = description
        self.intention = intention

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.description is not None:
            result['description'] = self.description
        if self.intention is not None:
            result['intention'] = self.intention
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('intention') is not None:
            self.intention = m.get('intention')
        return self


class GetCustomerInsightResponseBodyResultTagAiTag(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
        value: str = None,
    ):
        self.code = code
        self.name = name
        self.value = value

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
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class GetCustomerInsightResponseBodyResultTagUserTag(TeaModel):
    def __init__(
        self,
        code: str = None,
        value: str = None,
    ):
        self.code = code
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class GetCustomerInsightResponseBodyResultTag(TeaModel):
    def __init__(
        self,
        ai_tag: List[GetCustomerInsightResponseBodyResultTagAiTag] = None,
        user_tag: List[GetCustomerInsightResponseBodyResultTagUserTag] = None,
    ):
        self.ai_tag = ai_tag
        self.user_tag = user_tag

    def validate(self):
        if self.ai_tag:
            for k in self.ai_tag:
                if k:
                    k.validate()
        if self.user_tag:
            for k in self.user_tag:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['aiTag'] = []
        if self.ai_tag is not None:
            for k in self.ai_tag:
                result['aiTag'].append(k.to_map() if k else None)
        result['userTag'] = []
        if self.user_tag is not None:
            for k in self.user_tag:
                result['userTag'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ai_tag = []
        if m.get('aiTag') is not None:
            for k in m.get('aiTag'):
                temp_model = GetCustomerInsightResponseBodyResultTagAiTag()
                self.ai_tag.append(temp_model.from_map(k))
        self.user_tag = []
        if m.get('userTag') is not None:
            for k in m.get('userTag'):
                temp_model = GetCustomerInsightResponseBodyResultTagUserTag()
                self.user_tag.append(temp_model.from_map(k))
        return self


class GetCustomerInsightResponseBodyResult(TeaModel):
    def __init__(
        self,
        intention: GetCustomerInsightResponseBodyResultIntention = None,
        tag: GetCustomerInsightResponseBodyResultTag = None,
    ):
        self.intention = intention
        self.tag = tag

    def validate(self):
        if self.intention:
            self.intention.validate()
        if self.tag:
            self.tag.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.intention is not None:
            result['intention'] = self.intention.to_map()
        if self.tag is not None:
            result['tag'] = self.tag.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('intention') is not None:
            temp_model = GetCustomerInsightResponseBodyResultIntention()
            self.intention = temp_model.from_map(m['intention'])
        if m.get('tag') is not None:
            temp_model = GetCustomerInsightResponseBodyResultTag()
            self.tag = temp_model.from_map(m['tag'])
        return self


class GetCustomerInsightResponseBody(TeaModel):
    def __init__(
        self,
        result: GetCustomerInsightResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetCustomerInsightResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetCustomerInsightResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetCustomerInsightResponseBody = None,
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
            temp_model = GetCustomerInsightResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetKanjianDeviceHeaders(TeaModel):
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


class GetKanjianDeviceRequest(TeaModel):
    def __init__(
        self,
        device_sn: str = None,
    ):
        # This parameter is required.
        self.device_sn = device_sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        return self


class GetKanjianDeviceResponseBodyResult(TeaModel):
    def __init__(
        self,
        battery_level: int = None,
        bind_status: str = None,
        charge_status: bool = None,
        cover_status: str = None,
        device_name: str = None,
        device_sn: str = None,
        firmware_version: str = None,
        online_status: str = None,
        recording_start_time_ms: int = None,
        signal_strength: int = None,
        storage_free_mb: int = None,
        storage_total_mb: int = None,
        work_status: str = None,
    ):
        self.battery_level = battery_level
        self.bind_status = bind_status
        self.charge_status = charge_status
        self.cover_status = cover_status
        self.device_name = device_name
        self.device_sn = device_sn
        self.firmware_version = firmware_version
        self.online_status = online_status
        self.recording_start_time_ms = recording_start_time_ms
        self.signal_strength = signal_strength
        self.storage_free_mb = storage_free_mb
        self.storage_total_mb = storage_total_mb
        self.work_status = work_status

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.battery_level is not None:
            result['batteryLevel'] = self.battery_level
        if self.bind_status is not None:
            result['bindStatus'] = self.bind_status
        if self.charge_status is not None:
            result['chargeStatus'] = self.charge_status
        if self.cover_status is not None:
            result['coverStatus'] = self.cover_status
        if self.device_name is not None:
            result['deviceName'] = self.device_name
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        if self.firmware_version is not None:
            result['firmwareVersion'] = self.firmware_version
        if self.online_status is not None:
            result['onlineStatus'] = self.online_status
        if self.recording_start_time_ms is not None:
            result['recordingStartTimeMs'] = self.recording_start_time_ms
        if self.signal_strength is not None:
            result['signalStrength'] = self.signal_strength
        if self.storage_free_mb is not None:
            result['storageFreeMb'] = self.storage_free_mb
        if self.storage_total_mb is not None:
            result['storageTotalMb'] = self.storage_total_mb
        if self.work_status is not None:
            result['workStatus'] = self.work_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('batteryLevel') is not None:
            self.battery_level = m.get('batteryLevel')
        if m.get('bindStatus') is not None:
            self.bind_status = m.get('bindStatus')
        if m.get('chargeStatus') is not None:
            self.charge_status = m.get('chargeStatus')
        if m.get('coverStatus') is not None:
            self.cover_status = m.get('coverStatus')
        if m.get('deviceName') is not None:
            self.device_name = m.get('deviceName')
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        if m.get('firmwareVersion') is not None:
            self.firmware_version = m.get('firmwareVersion')
        if m.get('onlineStatus') is not None:
            self.online_status = m.get('onlineStatus')
        if m.get('recordingStartTimeMs') is not None:
            self.recording_start_time_ms = m.get('recordingStartTimeMs')
        if m.get('signalStrength') is not None:
            self.signal_strength = m.get('signalStrength')
        if m.get('storageFreeMb') is not None:
            self.storage_free_mb = m.get('storageFreeMb')
        if m.get('storageTotalMb') is not None:
            self.storage_total_mb = m.get('storageTotalMb')
        if m.get('workStatus') is not None:
            self.work_status = m.get('workStatus')
        return self


class GetKanjianDeviceResponseBody(TeaModel):
    def __init__(
        self,
        result: GetKanjianDeviceResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetKanjianDeviceResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetKanjianDeviceResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetKanjianDeviceResponseBody = None,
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
            temp_model = GetKanjianDeviceResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetKanjianRecordHeaders(TeaModel):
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


class GetKanjianRecordRequest(TeaModel):
    def __init__(
        self,
        record_id: str = None,
    ):
        # This parameter is required.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class GetKanjianRecordResponseBodyResultFields(TeaModel):
    def __init__(
        self,
        id: str = None,
        label: str = None,
        list_visible: bool = None,
        status: str = None,
        type: str = None,
        value: Any = None,
    ):
        self.id = id
        self.label = label
        self.list_visible = list_visible
        self.status = status
        self.type = type
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.id is not None:
            result['id'] = self.id
        if self.label is not None:
            result['label'] = self.label
        if self.list_visible is not None:
            result['listVisible'] = self.list_visible
        if self.status is not None:
            result['status'] = self.status
        if self.type is not None:
            result['type'] = self.type
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('label') is not None:
            self.label = m.get('label')
        if m.get('listVisible') is not None:
            self.list_visible = m.get('listVisible')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('type') is not None:
            self.type = m.get('type')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class GetKanjianRecordResponseBodyResult(TeaModel):
    def __init__(
        self,
        ai_description: str = None,
        biz_id: str = None,
        device_sn: str = None,
        duration: int = None,
        end_time: int = None,
        execution_id: str = None,
        fields: List[GetKanjianRecordResponseBodyResultFields] = None,
        main_task_id: str = None,
        main_task_title: str = None,
        media_url: str = None,
        reason: str = None,
        record_id: str = None,
        report_content: str = None,
        source: str = None,
        start_time: int = None,
        status: str = None,
        summary: str = None,
        thumbnail_url: str = None,
        title: str = None,
        upload_progress: int = None,
        version_no: int = None,
    ):
        self.ai_description = ai_description
        self.biz_id = biz_id
        self.device_sn = device_sn
        self.duration = duration
        self.end_time = end_time
        self.execution_id = execution_id
        self.fields = fields
        self.main_task_id = main_task_id
        self.main_task_title = main_task_title
        self.media_url = media_url
        self.reason = reason
        self.record_id = record_id
        self.report_content = report_content
        self.source = source
        self.start_time = start_time
        self.status = status
        self.summary = summary
        self.thumbnail_url = thumbnail_url
        self.title = title
        self.upload_progress = upload_progress
        self.version_no = version_no

    def validate(self):
        if self.fields:
            for k in self.fields:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.ai_description is not None:
            result['aiDescription'] = self.ai_description
        if self.biz_id is not None:
            result['bizId'] = self.biz_id
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        if self.duration is not None:
            result['duration'] = self.duration
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.execution_id is not None:
            result['executionId'] = self.execution_id
        result['fields'] = []
        if self.fields is not None:
            for k in self.fields:
                result['fields'].append(k.to_map() if k else None)
        if self.main_task_id is not None:
            result['mainTaskId'] = self.main_task_id
        if self.main_task_title is not None:
            result['mainTaskTitle'] = self.main_task_title
        if self.media_url is not None:
            result['mediaUrl'] = self.media_url
        if self.reason is not None:
            result['reason'] = self.reason
        if self.record_id is not None:
            result['recordId'] = self.record_id
        if self.report_content is not None:
            result['reportContent'] = self.report_content
        if self.source is not None:
            result['source'] = self.source
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.status is not None:
            result['status'] = self.status
        if self.summary is not None:
            result['summary'] = self.summary
        if self.thumbnail_url is not None:
            result['thumbnailUrl'] = self.thumbnail_url
        if self.title is not None:
            result['title'] = self.title
        if self.upload_progress is not None:
            result['uploadProgress'] = self.upload_progress
        if self.version_no is not None:
            result['versionNo'] = self.version_no
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiDescription') is not None:
            self.ai_description = m.get('aiDescription')
        if m.get('bizId') is not None:
            self.biz_id = m.get('bizId')
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('executionId') is not None:
            self.execution_id = m.get('executionId')
        self.fields = []
        if m.get('fields') is not None:
            for k in m.get('fields'):
                temp_model = GetKanjianRecordResponseBodyResultFields()
                self.fields.append(temp_model.from_map(k))
        if m.get('mainTaskId') is not None:
            self.main_task_id = m.get('mainTaskId')
        if m.get('mainTaskTitle') is not None:
            self.main_task_title = m.get('mainTaskTitle')
        if m.get('mediaUrl') is not None:
            self.media_url = m.get('mediaUrl')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        if m.get('reportContent') is not None:
            self.report_content = m.get('reportContent')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('summary') is not None:
            self.summary = m.get('summary')
        if m.get('thumbnailUrl') is not None:
            self.thumbnail_url = m.get('thumbnailUrl')
        if m.get('title') is not None:
            self.title = m.get('title')
        if m.get('uploadProgress') is not None:
            self.upload_progress = m.get('uploadProgress')
        if m.get('versionNo') is not None:
            self.version_no = m.get('versionNo')
        return self


class GetKanjianRecordResponseBody(TeaModel):
    def __init__(
        self,
        result: GetKanjianRecordResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetKanjianRecordResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetKanjianRecordResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetKanjianRecordResponseBody = None,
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
            temp_model = GetKanjianRecordResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetKanjianTaskHeaders(TeaModel):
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


class GetKanjianTaskRequest(TeaModel):
    def __init__(
        self,
        task_id: str = None,
    ):
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class GetKanjianTaskResponseBodyResultReportFieldsOptions(TeaModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
    ):
        self.description = description
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.description is not None:
            result['description'] = self.description
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetKanjianTaskResponseBodyResultReportFields(TeaModel):
    def __init__(
        self,
        id: str = None,
        label: str = None,
        list_visible: bool = None,
        options: List[GetKanjianTaskResponseBodyResultReportFieldsOptions] = None,
        requirement: str = None,
        type: str = None,
    ):
        self.id = id
        self.label = label
        self.list_visible = list_visible
        self.options = options
        self.requirement = requirement
        self.type = type

    def validate(self):
        if self.options:
            for k in self.options:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.id is not None:
            result['id'] = self.id
        if self.label is not None:
            result['label'] = self.label
        if self.list_visible is not None:
            result['listVisible'] = self.list_visible
        result['options'] = []
        if self.options is not None:
            for k in self.options:
                result['options'].append(k.to_map() if k else None)
        if self.requirement is not None:
            result['requirement'] = self.requirement
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('label') is not None:
            self.label = m.get('label')
        if m.get('listVisible') is not None:
            self.list_visible = m.get('listVisible')
        self.options = []
        if m.get('options') is not None:
            for k in m.get('options'):
                temp_model = GetKanjianTaskResponseBodyResultReportFieldsOptions()
                self.options.append(temp_model.from_map(k))
        if m.get('requirement') is not None:
            self.requirement = m.get('requirement')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class GetKanjianTaskResponseBodyResultSubTasks(TeaModel):
    def __init__(
        self,
        instruction: str = None,
        name: str = None,
        options: List[str] = None,
        task_id: str = None,
        type: str = None,
    ):
        self.instruction = instruction
        self.name = name
        self.options = options
        self.task_id = task_id
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.instruction is not None:
            result['instruction'] = self.instruction
        if self.name is not None:
            result['name'] = self.name
        if self.options is not None:
            result['options'] = self.options
        if self.task_id is not None:
            result['taskId'] = self.task_id
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instruction') is not None:
            self.instruction = m.get('instruction')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('options') is not None:
            self.options = m.get('options')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class GetKanjianTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        admin_user_ids: List[str] = None,
        creator_user_id: str = None,
        description: str = None,
        executor_user_ids: List[str] = None,
        gmt_creation: int = None,
        gmt_modification: int = None,
        name: str = None,
        report_content: str = None,
        report_fields: List[GetKanjianTaskResponseBodyResultReportFields] = None,
        status: str = None,
        sub_tasks: List[GetKanjianTaskResponseBodyResultSubTasks] = None,
        task_id: str = None,
    ):
        self.admin_user_ids = admin_user_ids
        self.creator_user_id = creator_user_id
        self.description = description
        self.executor_user_ids = executor_user_ids
        self.gmt_creation = gmt_creation
        self.gmt_modification = gmt_modification
        self.name = name
        self.report_content = report_content
        self.report_fields = report_fields
        self.status = status
        self.sub_tasks = sub_tasks
        self.task_id = task_id

    def validate(self):
        if self.report_fields:
            for k in self.report_fields:
                if k:
                    k.validate()
        if self.sub_tasks:
            for k in self.sub_tasks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.admin_user_ids is not None:
            result['adminUserIds'] = self.admin_user_ids
        if self.creator_user_id is not None:
            result['creatorUserId'] = self.creator_user_id
        if self.description is not None:
            result['description'] = self.description
        if self.executor_user_ids is not None:
            result['executorUserIds'] = self.executor_user_ids
        if self.gmt_creation is not None:
            result['gmtCreation'] = self.gmt_creation
        if self.gmt_modification is not None:
            result['gmtModification'] = self.gmt_modification
        if self.name is not None:
            result['name'] = self.name
        if self.report_content is not None:
            result['reportContent'] = self.report_content
        result['reportFields'] = []
        if self.report_fields is not None:
            for k in self.report_fields:
                result['reportFields'].append(k.to_map() if k else None)
        if self.status is not None:
            result['status'] = self.status
        result['subTasks'] = []
        if self.sub_tasks is not None:
            for k in self.sub_tasks:
                result['subTasks'].append(k.to_map() if k else None)
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adminUserIds') is not None:
            self.admin_user_ids = m.get('adminUserIds')
        if m.get('creatorUserId') is not None:
            self.creator_user_id = m.get('creatorUserId')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('executorUserIds') is not None:
            self.executor_user_ids = m.get('executorUserIds')
        if m.get('gmtCreation') is not None:
            self.gmt_creation = m.get('gmtCreation')
        if m.get('gmtModification') is not None:
            self.gmt_modification = m.get('gmtModification')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('reportContent') is not None:
            self.report_content = m.get('reportContent')
        self.report_fields = []
        if m.get('reportFields') is not None:
            for k in m.get('reportFields'):
                temp_model = GetKanjianTaskResponseBodyResultReportFields()
                self.report_fields.append(temp_model.from_map(k))
        if m.get('status') is not None:
            self.status = m.get('status')
        self.sub_tasks = []
        if m.get('subTasks') is not None:
            for k in m.get('subTasks'):
                temp_model = GetKanjianTaskResponseBodyResultSubTasks()
                self.sub_tasks.append(temp_model.from_map(k))
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class GetKanjianTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: GetKanjianTaskResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetKanjianTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetKanjianTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetKanjianTaskResponseBody = None,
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
            temp_model = GetKanjianTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetRecordingScheduleHeaders(TeaModel):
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


class GetRecordingScheduleRequest(TeaModel):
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


class GetRecordingScheduleResponseBodyResult(TeaModel):
    def __init__(
        self,
        business_order: str = None,
        end_time: int = None,
        sn: str = None,
        start_time: int = None,
        status: int = None,
        task_id: str = None,
    ):
        self.business_order = business_order
        self.end_time = end_time
        self.sn = sn
        self.start_time = start_time
        self.status = status
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.business_order is not None:
            result['businessOrder'] = self.business_order
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.sn is not None:
            result['sn'] = self.sn
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.status is not None:
            result['status'] = self.status
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('businessOrder') is not None:
            self.business_order = m.get('businessOrder')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class GetRecordingScheduleResponseBody(TeaModel):
    def __init__(
        self,
        result: GetRecordingScheduleResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetRecordingScheduleResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetRecordingScheduleResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetRecordingScheduleResponseBody = None,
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
            temp_model = GetRecordingScheduleResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetServiceChapterSummaryHeaders(TeaModel):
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


class GetServiceChapterSummaryRequest(TeaModel):
    def __init__(
        self,
        record_id: str = None,
    ):
        # This parameter is required.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class GetServiceChapterSummaryResponseBodyResult(TeaModel):
    def __init__(
        self,
        content: str = None,
        name: str = None,
    ):
        self.content = content
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.content is not None:
            result['content'] = self.content
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetServiceChapterSummaryResponseBody(TeaModel):
    def __init__(
        self,
        next_token: str = None,
        result: List[GetServiceChapterSummaryResponseBodyResult] = None,
        total_count: int = None,
    ):
        self.next_token = next_token
        self.result = result
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = GetServiceChapterSummaryResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class GetServiceChapterSummaryResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetServiceChapterSummaryResponseBody = None,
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
            temp_model = GetServiceChapterSummaryResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetServiceChatSummaryHeaders(TeaModel):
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


class GetServiceChatSummaryRequest(TeaModel):
    def __init__(
        self,
        record_id: str = None,
    ):
        # This parameter is required.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class GetServiceChatSummaryResponseBodyResultBasic(TeaModel):
    def __init__(
        self,
        content: str = None,
        name: str = None,
    ):
        self.content = content
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.content is not None:
            result['content'] = self.content
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetServiceChatSummaryResponseBodyResultProductItemList(TeaModel):
    def __init__(
        self,
        content: str = None,
        name: str = None,
    ):
        self.content = content
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.content is not None:
            result['content'] = self.content
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetServiceChatSummaryResponseBodyResultProduct(TeaModel):
    def __init__(
        self,
        item_list: List[GetServiceChatSummaryResponseBodyResultProductItemList] = None,
        product: str = None,
    ):
        self.item_list = item_list
        self.product = product

    def validate(self):
        if self.item_list:
            for k in self.item_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['itemList'] = []
        if self.item_list is not None:
            for k in self.item_list:
                result['itemList'].append(k.to_map() if k else None)
        if self.product is not None:
            result['product'] = self.product
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.item_list = []
        if m.get('itemList') is not None:
            for k in m.get('itemList'):
                temp_model = GetServiceChatSummaryResponseBodyResultProductItemList()
                self.item_list.append(temp_model.from_map(k))
        if m.get('product') is not None:
            self.product = m.get('product')
        return self


class GetServiceChatSummaryResponseBodyResult(TeaModel):
    def __init__(
        self,
        basic: List[GetServiceChatSummaryResponseBodyResultBasic] = None,
        product: List[GetServiceChatSummaryResponseBodyResultProduct] = None,
    ):
        self.basic = basic
        self.product = product

    def validate(self):
        if self.basic:
            for k in self.basic:
                if k:
                    k.validate()
        if self.product:
            for k in self.product:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['basic'] = []
        if self.basic is not None:
            for k in self.basic:
                result['basic'].append(k.to_map() if k else None)
        result['product'] = []
        if self.product is not None:
            for k in self.product:
                result['product'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.basic = []
        if m.get('basic') is not None:
            for k in m.get('basic'):
                temp_model = GetServiceChatSummaryResponseBodyResultBasic()
                self.basic.append(temp_model.from_map(k))
        self.product = []
        if m.get('product') is not None:
            for k in m.get('product'):
                temp_model = GetServiceChatSummaryResponseBodyResultProduct()
                self.product.append(temp_model.from_map(k))
        return self


class GetServiceChatSummaryResponseBody(TeaModel):
    def __init__(
        self,
        result: GetServiceChatSummaryResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetServiceChatSummaryResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetServiceChatSummaryResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetServiceChatSummaryResponseBody = None,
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
            temp_model = GetServiceChatSummaryResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetServiceQualityInspectionHeaders(TeaModel):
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


class GetServiceQualityInspectionRequest(TeaModel):
    def __init__(
        self,
        record_id: str = None,
    ):
        # This parameter is required.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class GetServiceQualityInspectionResponseBodyResultGroupListItemListCitations(TeaModel):
    def __init__(
        self,
        content: str = None,
        time: int = None,
    ):
        self.content = content
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.content is not None:
            result['content'] = self.content
        if self.time is not None:
            result['time'] = self.time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')
        if m.get('time') is not None:
            self.time = m.get('time')
        return self


class GetServiceQualityInspectionResponseBodyResultGroupListItemList(TeaModel):
    def __init__(
        self,
        citations: List[GetServiceQualityInspectionResponseBodyResultGroupListItemListCitations] = None,
        decimal_score: float = None,
        flow_name: str = None,
        highlights: str = None,
        is_hit: str = None,
        name: str = None,
        reason: str = None,
        score: int = None,
        script: str = None,
    ):
        self.citations = citations
        self.decimal_score = decimal_score
        self.flow_name = flow_name
        self.highlights = highlights
        self.is_hit = is_hit
        self.name = name
        self.reason = reason
        self.score = score
        self.script = script

    def validate(self):
        if self.citations:
            for k in self.citations:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['citations'] = []
        if self.citations is not None:
            for k in self.citations:
                result['citations'].append(k.to_map() if k else None)
        if self.decimal_score is not None:
            result['decimalScore'] = self.decimal_score
        if self.flow_name is not None:
            result['flowName'] = self.flow_name
        if self.highlights is not None:
            result['highlights'] = self.highlights
        if self.is_hit is not None:
            result['isHit'] = self.is_hit
        if self.name is not None:
            result['name'] = self.name
        if self.reason is not None:
            result['reason'] = self.reason
        if self.score is not None:
            result['score'] = self.score
        if self.script is not None:
            result['script'] = self.script
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.citations = []
        if m.get('citations') is not None:
            for k in m.get('citations'):
                temp_model = GetServiceQualityInspectionResponseBodyResultGroupListItemListCitations()
                self.citations.append(temp_model.from_map(k))
        if m.get('decimalScore') is not None:
            self.decimal_score = m.get('decimalScore')
        if m.get('flowName') is not None:
            self.flow_name = m.get('flowName')
        if m.get('highlights') is not None:
            self.highlights = m.get('highlights')
        if m.get('isHit') is not None:
            self.is_hit = m.get('isHit')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        if m.get('score') is not None:
            self.score = m.get('score')
        if m.get('script') is not None:
            self.script = m.get('script')
        return self


class GetServiceQualityInspectionResponseBodyResultGroupList(TeaModel):
    def __init__(
        self,
        decimal_score: float = None,
        item_list: List[GetServiceQualityInspectionResponseBodyResultGroupListItemList] = None,
        name: str = None,
        score: int = None,
    ):
        self.decimal_score = decimal_score
        self.item_list = item_list
        self.name = name
        self.score = score

    def validate(self):
        if self.item_list:
            for k in self.item_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.decimal_score is not None:
            result['decimalScore'] = self.decimal_score
        result['itemList'] = []
        if self.item_list is not None:
            for k in self.item_list:
                result['itemList'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        if self.score is not None:
            result['score'] = self.score
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('decimalScore') is not None:
            self.decimal_score = m.get('decimalScore')
        self.item_list = []
        if m.get('itemList') is not None:
            for k in m.get('itemList'):
                temp_model = GetServiceQualityInspectionResponseBodyResultGroupListItemList()
                self.item_list.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('score') is not None:
            self.score = m.get('score')
        return self


class GetServiceQualityInspectionResponseBodyResult(TeaModel):
    def __init__(
        self,
        group_list: List[GetServiceQualityInspectionResponseBodyResultGroupList] = None,
        score: int = None,
        summary: str = None,
    ):
        self.group_list = group_list
        self.score = score
        self.summary = summary

    def validate(self):
        if self.group_list:
            for k in self.group_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['groupList'] = []
        if self.group_list is not None:
            for k in self.group_list:
                result['groupList'].append(k.to_map() if k else None)
        if self.score is not None:
            result['score'] = self.score
        if self.summary is not None:
            result['summary'] = self.summary
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.group_list = []
        if m.get('groupList') is not None:
            for k in m.get('groupList'):
                temp_model = GetServiceQualityInspectionResponseBodyResultGroupList()
                self.group_list.append(temp_model.from_map(k))
        if m.get('score') is not None:
            self.score = m.get('score')
        if m.get('summary') is not None:
            self.summary = m.get('summary')
        return self


class GetServiceQualityInspectionResponseBody(TeaModel):
    def __init__(
        self,
        result: GetServiceQualityInspectionResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetServiceQualityInspectionResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetServiceQualityInspectionResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetServiceQualityInspectionResponseBody = None,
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
            temp_model = GetServiceQualityInspectionResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetServiceRecordHeaders(TeaModel):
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


class GetServiceRecordRequest(TeaModel):
    def __init__(
        self,
        id: str = None,
    ):
        # This parameter is required.
        self.id = id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.id is not None:
            result['id'] = self.id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        return self


class GetServiceRecordResponseBodyResultSceneInfo(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetServiceRecordResponseBodyResultTeam(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetServiceRecordResponseBodyResultUser(TeaModel):
    def __init__(
        self,
        name: str = None,
        user_id: str = None,
    ):
        self.name = name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class GetServiceRecordResponseBodyResult(TeaModel):
    def __init__(
        self,
        customer_id: str = None,
        device_sn: str = None,
        duration: str = None,
        end_timestamp: int = None,
        out_biz_data: str = None,
        quality_inspection_score: int = None,
        record_id: str = None,
        scene_info: GetServiceRecordResponseBodyResultSceneInfo = None,
        start_timestamp: int = None,
        team: GetServiceRecordResponseBodyResultTeam = None,
        user: GetServiceRecordResponseBodyResultUser = None,
        valid: bool = None,
    ):
        self.customer_id = customer_id
        self.device_sn = device_sn
        self.duration = duration
        self.end_timestamp = end_timestamp
        self.out_biz_data = out_biz_data
        self.quality_inspection_score = quality_inspection_score
        self.record_id = record_id
        self.scene_info = scene_info
        self.start_timestamp = start_timestamp
        self.team = team
        self.user = user
        self.valid = valid

    def validate(self):
        if self.scene_info:
            self.scene_info.validate()
        if self.team:
            self.team.validate()
        if self.user:
            self.user.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.customer_id is not None:
            result['customerId'] = self.customer_id
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        if self.duration is not None:
            result['duration'] = self.duration
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.out_biz_data is not None:
            result['outBizData'] = self.out_biz_data
        if self.quality_inspection_score is not None:
            result['qualityInspectionScore'] = self.quality_inspection_score
        if self.record_id is not None:
            result['recordId'] = self.record_id
        if self.scene_info is not None:
            result['sceneInfo'] = self.scene_info.to_map()
        if self.start_timestamp is not None:
            result['startTimestamp'] = self.start_timestamp
        if self.team is not None:
            result['team'] = self.team.to_map()
        if self.user is not None:
            result['user'] = self.user.to_map()
        if self.valid is not None:
            result['valid'] = self.valid
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('customerId') is not None:
            self.customer_id = m.get('customerId')
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('outBizData') is not None:
            self.out_biz_data = m.get('outBizData')
        if m.get('qualityInspectionScore') is not None:
            self.quality_inspection_score = m.get('qualityInspectionScore')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        if m.get('sceneInfo') is not None:
            temp_model = GetServiceRecordResponseBodyResultSceneInfo()
            self.scene_info = temp_model.from_map(m['sceneInfo'])
        if m.get('startTimestamp') is not None:
            self.start_timestamp = m.get('startTimestamp')
        if m.get('team') is not None:
            temp_model = GetServiceRecordResponseBodyResultTeam()
            self.team = temp_model.from_map(m['team'])
        if m.get('user') is not None:
            temp_model = GetServiceRecordResponseBodyResultUser()
            self.user = temp_model.from_map(m['user'])
        if m.get('valid') is not None:
            self.valid = m.get('valid')
        return self


class GetServiceRecordResponseBody(TeaModel):
    def __init__(
        self,
        result: GetServiceRecordResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetServiceRecordResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetServiceRecordResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetServiceRecordResponseBody = None,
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
            temp_model = GetServiceRecordResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetServiceRecordTranscriptHeaders(TeaModel):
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


class GetServiceRecordTranscriptRequest(TeaModel):
    def __init__(
        self,
        id: str = None,
    ):
        # This parameter is required.
        self.id = id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.id is not None:
            result['id'] = self.id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        return self


class GetServiceRecordTranscriptResponseBodyResultAudionTextDataList(TeaModel):
    def __init__(
        self,
        channel: str = None,
        end_time: str = None,
        start_time: str = None,
        text: str = None,
    ):
        self.channel = channel
        self.end_time = end_time
        self.start_time = start_time
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.channel is not None:
            result['channel'] = self.channel
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.text is not None:
            result['text'] = self.text
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('text') is not None:
            self.text = m.get('text')
        return self


class GetServiceRecordTranscriptResponseBodyResultAudionText(TeaModel):
    def __init__(
        self,
        data_list: List[GetServiceRecordTranscriptResponseBodyResultAudionTextDataList] = None,
        status: str = None,
    ):
        self.data_list = data_list
        self.status = status

    def validate(self):
        if self.data_list:
            for k in self.data_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['dataList'] = []
        if self.data_list is not None:
            for k in self.data_list:
                result['dataList'].append(k.to_map() if k else None)
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_list = []
        if m.get('dataList') is not None:
            for k in m.get('dataList'):
                temp_model = GetServiceRecordTranscriptResponseBodyResultAudionTextDataList()
                self.data_list.append(temp_model.from_map(k))
        if m.get('status') is not None:
            self.status = m.get('status')
        return self


class GetServiceRecordTranscriptResponseBodyResultEnhanceChatContentDataList(TeaModel):
    def __init__(
        self,
        channel: str = None,
        end_time: str = None,
        start_time: str = None,
        text: str = None,
    ):
        self.channel = channel
        self.end_time = end_time
        self.start_time = start_time
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.channel is not None:
            result['channel'] = self.channel
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.text is not None:
            result['text'] = self.text
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('text') is not None:
            self.text = m.get('text')
        return self


class GetServiceRecordTranscriptResponseBodyResultEnhanceChatContent(TeaModel):
    def __init__(
        self,
        data_list: List[GetServiceRecordTranscriptResponseBodyResultEnhanceChatContentDataList] = None,
        status: str = None,
    ):
        self.data_list = data_list
        self.status = status

    def validate(self):
        if self.data_list:
            for k in self.data_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['dataList'] = []
        if self.data_list is not None:
            for k in self.data_list:
                result['dataList'].append(k.to_map() if k else None)
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_list = []
        if m.get('dataList') is not None:
            for k in m.get('dataList'):
                temp_model = GetServiceRecordTranscriptResponseBodyResultEnhanceChatContentDataList()
                self.data_list.append(temp_model.from_map(k))
        if m.get('status') is not None:
            self.status = m.get('status')
        return self


class GetServiceRecordTranscriptResponseBodyResultSpeakerDataList(TeaModel):
    def __init__(
        self,
        channel: str = None,
        role: str = None,
    ):
        self.channel = channel
        self.role = role

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.channel is not None:
            result['channel'] = self.channel
        if self.role is not None:
            result['role'] = self.role
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')
        if m.get('role') is not None:
            self.role = m.get('role')
        return self


class GetServiceRecordTranscriptResponseBodyResultSpeaker(TeaModel):
    def __init__(
        self,
        data_list: List[GetServiceRecordTranscriptResponseBodyResultSpeakerDataList] = None,
        status: str = None,
    ):
        self.data_list = data_list
        self.status = status

    def validate(self):
        if self.data_list:
            for k in self.data_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['dataList'] = []
        if self.data_list is not None:
            for k in self.data_list:
                result['dataList'].append(k.to_map() if k else None)
        if self.status is not None:
            result['status'] = self.status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data_list = []
        if m.get('dataList') is not None:
            for k in m.get('dataList'):
                temp_model = GetServiceRecordTranscriptResponseBodyResultSpeakerDataList()
                self.data_list.append(temp_model.from_map(k))
        if m.get('status') is not None:
            self.status = m.get('status')
        return self


class GetServiceRecordTranscriptResponseBodyResult(TeaModel):
    def __init__(
        self,
        audion_text: GetServiceRecordTranscriptResponseBodyResultAudionText = None,
        enhance_chat_content: GetServiceRecordTranscriptResponseBodyResultEnhanceChatContent = None,
        speaker: GetServiceRecordTranscriptResponseBodyResultSpeaker = None,
    ):
        self.audion_text = audion_text
        self.enhance_chat_content = enhance_chat_content
        self.speaker = speaker

    def validate(self):
        if self.audion_text:
            self.audion_text.validate()
        if self.enhance_chat_content:
            self.enhance_chat_content.validate()
        if self.speaker:
            self.speaker.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.audion_text is not None:
            result['audionText'] = self.audion_text.to_map()
        if self.enhance_chat_content is not None:
            result['enhanceChatContent'] = self.enhance_chat_content.to_map()
        if self.speaker is not None:
            result['speaker'] = self.speaker.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('audionText') is not None:
            temp_model = GetServiceRecordTranscriptResponseBodyResultAudionText()
            self.audion_text = temp_model.from_map(m['audionText'])
        if m.get('enhanceChatContent') is not None:
            temp_model = GetServiceRecordTranscriptResponseBodyResultEnhanceChatContent()
            self.enhance_chat_content = temp_model.from_map(m['enhanceChatContent'])
        if m.get('speaker') is not None:
            temp_model = GetServiceRecordTranscriptResponseBodyResultSpeaker()
            self.speaker = temp_model.from_map(m['speaker'])
        return self


class GetServiceRecordTranscriptResponseBody(TeaModel):
    def __init__(
        self,
        result: GetServiceRecordTranscriptResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetServiceRecordTranscriptResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetServiceRecordTranscriptResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetServiceRecordTranscriptResponseBody = None,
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
            temp_model = GetServiceRecordTranscriptResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetSolutionConfigHeaders(TeaModel):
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


class GetSolutionConfigRequest(TeaModel):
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


class GetSolutionConfigResponseBodyResultDialectList(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetSolutionConfigResponseBodyResultSolutionListSceneList(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetSolutionConfigResponseBodyResultSolutionList(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
        scene_list: List[GetSolutionConfigResponseBodyResultSolutionListSceneList] = None,
    ):
        self.code = code
        self.name = name
        self.scene_list = scene_list

    def validate(self):
        if self.scene_list:
            for k in self.scene_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.name is not None:
            result['name'] = self.name
        result['sceneList'] = []
        if self.scene_list is not None:
            for k in self.scene_list:
                result['sceneList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.scene_list = []
        if m.get('sceneList') is not None:
            for k in m.get('sceneList'):
                temp_model = GetSolutionConfigResponseBodyResultSolutionListSceneList()
                self.scene_list.append(temp_model.from_map(k))
        return self


class GetSolutionConfigResponseBodyResult(TeaModel):
    def __init__(
        self,
        dialect_list: List[GetSolutionConfigResponseBodyResultDialectList] = None,
        solution_list: List[GetSolutionConfigResponseBodyResultSolutionList] = None,
    ):
        self.dialect_list = dialect_list
        self.solution_list = solution_list

    def validate(self):
        if self.dialect_list:
            for k in self.dialect_list:
                if k:
                    k.validate()
        if self.solution_list:
            for k in self.solution_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['dialectList'] = []
        if self.dialect_list is not None:
            for k in self.dialect_list:
                result['dialectList'].append(k.to_map() if k else None)
        result['solutionList'] = []
        if self.solution_list is not None:
            for k in self.solution_list:
                result['solutionList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.dialect_list = []
        if m.get('dialectList') is not None:
            for k in m.get('dialectList'):
                temp_model = GetSolutionConfigResponseBodyResultDialectList()
                self.dialect_list.append(temp_model.from_map(k))
        self.solution_list = []
        if m.get('solutionList') is not None:
            for k in m.get('solutionList'):
                temp_model = GetSolutionConfigResponseBodyResultSolutionList()
                self.solution_list.append(temp_model.from_map(k))
        return self


class GetSolutionConfigResponseBody(TeaModel):
    def __init__(
        self,
        result: GetSolutionConfigResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetSolutionConfigResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetSolutionConfigResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetSolutionConfigResponseBody = None,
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
            temp_model = GetSolutionConfigResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetTeamHeaders(TeaModel):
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


class GetTeamRequest(TeaModel):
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


class GetTeamResponseBodyResultSceneList(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetTeamResponseBodyResultTagListValueList(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class GetTeamResponseBodyResultTagList(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
        value_list: List[GetTeamResponseBodyResultTagListValueList] = None,
    ):
        self.code = code
        self.name = name
        self.value_list = value_list

    def validate(self):
        if self.value_list:
            for k in self.value_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.name is not None:
            result['name'] = self.name
        result['valueList'] = []
        if self.value_list is not None:
            for k in self.value_list:
                result['valueList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.value_list = []
        if m.get('valueList') is not None:
            for k in m.get('valueList'):
                temp_model = GetTeamResponseBodyResultTagListValueList()
                self.value_list.append(temp_model.from_map(k))
        return self


class GetTeamResponseBodyResult(TeaModel):
    def __init__(
        self,
        code: str = None,
        dialect_code: str = None,
        dialect_name: str = None,
        name: str = None,
        parent_team_code: str = None,
        scene_list: List[GetTeamResponseBodyResultSceneList] = None,
        solution_code: str = None,
        solution_name: str = None,
        tag_list: List[GetTeamResponseBodyResultTagList] = None,
    ):
        self.code = code
        self.dialect_code = dialect_code
        self.dialect_name = dialect_name
        self.name = name
        self.parent_team_code = parent_team_code
        self.scene_list = scene_list
        self.solution_code = solution_code
        self.solution_name = solution_name
        self.tag_list = tag_list

    def validate(self):
        if self.scene_list:
            for k in self.scene_list:
                if k:
                    k.validate()
        if self.tag_list:
            for k in self.tag_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.dialect_code is not None:
            result['dialectCode'] = self.dialect_code
        if self.dialect_name is not None:
            result['dialectName'] = self.dialect_name
        if self.name is not None:
            result['name'] = self.name
        if self.parent_team_code is not None:
            result['parentTeamCode'] = self.parent_team_code
        result['sceneList'] = []
        if self.scene_list is not None:
            for k in self.scene_list:
                result['sceneList'].append(k.to_map() if k else None)
        if self.solution_code is not None:
            result['solutionCode'] = self.solution_code
        if self.solution_name is not None:
            result['solutionName'] = self.solution_name
        result['tagList'] = []
        if self.tag_list is not None:
            for k in self.tag_list:
                result['tagList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('dialectCode') is not None:
            self.dialect_code = m.get('dialectCode')
        if m.get('dialectName') is not None:
            self.dialect_name = m.get('dialectName')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('parentTeamCode') is not None:
            self.parent_team_code = m.get('parentTeamCode')
        self.scene_list = []
        if m.get('sceneList') is not None:
            for k in m.get('sceneList'):
                temp_model = GetTeamResponseBodyResultSceneList()
                self.scene_list.append(temp_model.from_map(k))
        if m.get('solutionCode') is not None:
            self.solution_code = m.get('solutionCode')
        if m.get('solutionName') is not None:
            self.solution_name = m.get('solutionName')
        self.tag_list = []
        if m.get('tagList') is not None:
            for k in m.get('tagList'):
                temp_model = GetTeamResponseBodyResultTagList()
                self.tag_list.append(temp_model.from_map(k))
        return self


class GetTeamResponseBody(TeaModel):
    def __init__(
        self,
        result: GetTeamResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetTeamResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetTeamResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetTeamResponseBody = None,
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
            temp_model = GetTeamResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetTeamMemberHeaders(TeaModel):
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


class GetTeamMemberRequest(TeaModel):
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


class GetTeamMemberResponseBodyResultAdmins(TeaModel):
    def __init__(
        self,
        name: str = None,
        user_id: str = None,
    ):
        self.name = name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class GetTeamMemberResponseBodyResultMembers(TeaModel):
    def __init__(
        self,
        name: str = None,
        user_id: str = None,
    ):
        self.name = name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class GetTeamMemberResponseBodyResult(TeaModel):
    def __init__(
        self,
        admins: List[GetTeamMemberResponseBodyResultAdmins] = None,
        members: List[GetTeamMemberResponseBodyResultMembers] = None,
    ):
        self.admins = admins
        self.members = members

    def validate(self):
        if self.admins:
            for k in self.admins:
                if k:
                    k.validate()
        if self.members:
            for k in self.members:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['admins'] = []
        if self.admins is not None:
            for k in self.admins:
                result['admins'].append(k.to_map() if k else None)
        result['members'] = []
        if self.members is not None:
            for k in self.members:
                result['members'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.admins = []
        if m.get('admins') is not None:
            for k in m.get('admins'):
                temp_model = GetTeamMemberResponseBodyResultAdmins()
                self.admins.append(temp_model.from_map(k))
        self.members = []
        if m.get('members') is not None:
            for k in m.get('members'):
                temp_model = GetTeamMemberResponseBodyResultMembers()
                self.members.append(temp_model.from_map(k))
        return self


class GetTeamMemberResponseBody(TeaModel):
    def __init__(
        self,
        result: GetTeamMemberResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetTeamMemberResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetTeamMemberResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetTeamMemberResponseBody = None,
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
            temp_model = GetTeamMemberResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class GetTranscriptSummaryHeaders(TeaModel):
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


class GetTranscriptSummaryRequest(TeaModel):
    def __init__(
        self,
        device_type: str = None,
        file_id: str = None,
    ):
        # This parameter is required.
        self.device_type = device_type
        # This parameter is required.
        self.file_id = file_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_type is not None:
            result['deviceType'] = self.device_type
        if self.file_id is not None:
            result['fileId'] = self.file_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceType') is not None:
            self.device_type = m.get('deviceType')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        return self


class GetTranscriptSummaryResponseBodyResult(TeaModel):
    def __init__(
        self,
        content: str = None,
    ):
        self.content = content

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.content is not None:
            result['content'] = self.content
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')
        return self


class GetTranscriptSummaryResponseBody(TeaModel):
    def __init__(
        self,
        result: GetTranscriptSummaryResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = GetTranscriptSummaryResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class GetTranscriptSummaryResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: GetTranscriptSummaryResponseBody = None,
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
            temp_model = GetTranscriptSummaryResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListA1DeviceHeaders(TeaModel):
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


class ListA1DeviceRequest(TeaModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
    ):
        self.max_results = max_results
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        return self


class ListA1DeviceResponseBodyResultItems(TeaModel):
    def __init__(
        self,
        bind_timestamp: int = None,
        binding_status: str = None,
        device_model: str = None,
        device_name: str = None,
        sn: str = None,
        union_id: str = None,
    ):
        self.bind_timestamp = bind_timestamp
        self.binding_status = binding_status
        self.device_model = device_model
        self.device_name = device_name
        self.sn = sn
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bind_timestamp is not None:
            result['bindTimestamp'] = self.bind_timestamp
        if self.binding_status is not None:
            result['bindingStatus'] = self.binding_status
        if self.device_model is not None:
            result['deviceModel'] = self.device_model
        if self.device_name is not None:
            result['deviceName'] = self.device_name
        if self.sn is not None:
            result['sn'] = self.sn
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindTimestamp') is not None:
            self.bind_timestamp = m.get('bindTimestamp')
        if m.get('bindingStatus') is not None:
            self.binding_status = m.get('bindingStatus')
        if m.get('deviceModel') is not None:
            self.device_model = m.get('deviceModel')
        if m.get('deviceName') is not None:
            self.device_name = m.get('deviceName')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class ListA1DeviceResponseBodyResult(TeaModel):
    def __init__(
        self,
        items: List[ListA1DeviceResponseBodyResultItems] = None,
        next_token: str = None,
    ):
        self.items = items
        self.next_token = next_token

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
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = ListA1DeviceResponseBodyResultItems()
                self.items.append(temp_model.from_map(k))
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        return self


class ListA1DeviceResponseBody(TeaModel):
    def __init__(
        self,
        result: ListA1DeviceResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = ListA1DeviceResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class ListA1DeviceResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListA1DeviceResponseBody = None,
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
            temp_model = ListA1DeviceResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListA1IndustryUserDevicesHeaders(TeaModel):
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


class ListA1IndustryUserDevicesRequest(TeaModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        union_id: str = None,
    ):
        self.max_results = max_results
        self.next_token = next_token
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class ListA1IndustryUserDevicesResponseBodyResultItems(TeaModel):
    def __init__(
        self,
        device_model: str = None,
        sn: str = None,
    ):
        self.device_model = device_model
        self.sn = sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_model is not None:
            result['deviceModel'] = self.device_model
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceModel') is not None:
            self.device_model = m.get('deviceModel')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class ListA1IndustryUserDevicesResponseBodyResult(TeaModel):
    def __init__(
        self,
        items: List[ListA1IndustryUserDevicesResponseBodyResultItems] = None,
        next_token: str = None,
    ):
        self.items = items
        self.next_token = next_token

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
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = ListA1IndustryUserDevicesResponseBodyResultItems()
                self.items.append(temp_model.from_map(k))
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        return self


class ListA1IndustryUserDevicesResponseBody(TeaModel):
    def __init__(
        self,
        result: ListA1IndustryUserDevicesResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = ListA1IndustryUserDevicesResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class ListA1IndustryUserDevicesResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListA1IndustryUserDevicesResponseBody = None,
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
            temp_model = ListA1IndustryUserDevicesResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListCustomerHeaders(TeaModel):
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


class ListCustomerRequest(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        max_results: int = None,
        next_token: str = None,
        owner_user_id: str = None,
        start_time: int = None,
        team_code: str = None,
    ):
        self.end_time = end_time
        self.max_results = max_results
        self.next_token = next_token
        self.owner_user_id = owner_user_id
        self.start_time = start_time
        # This parameter is required.
        self.team_code = team_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.owner_user_id is not None:
            result['ownerUserId'] = self.owner_user_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('ownerUserId') is not None:
            self.owner_user_id = m.get('ownerUserId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        return self


class ListCustomerResponseBodyResult(TeaModel):
    def __init__(
        self,
        create_at: str = None,
        id: str = None,
        name: str = None,
        owner_user_id: str = None,
        phone: str = None,
        team_code: str = None,
    ):
        self.create_at = create_at
        self.id = id
        self.name = name
        self.owner_user_id = owner_user_id
        self.phone = phone
        self.team_code = team_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.create_at is not None:
            result['createAt'] = self.create_at
        if self.id is not None:
            result['id'] = self.id
        if self.name is not None:
            result['name'] = self.name
        if self.owner_user_id is not None:
            result['ownerUserId'] = self.owner_user_id
        if self.phone is not None:
            result['phone'] = self.phone
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createAt') is not None:
            self.create_at = m.get('createAt')
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('ownerUserId') is not None:
            self.owner_user_id = m.get('ownerUserId')
        if m.get('phone') is not None:
            self.phone = m.get('phone')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        return self


class ListCustomerResponseBody(TeaModel):
    def __init__(
        self,
        next_token: str = None,
        result: List[ListCustomerResponseBodyResult] = None,
        total_count: int = None,
    ):
        self.next_token = next_token
        self.result = result
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = ListCustomerResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class ListCustomerResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListCustomerResponseBody = None,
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
            temp_model = ListCustomerResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListDeviceHeaders(TeaModel):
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


class ListDeviceRequest(TeaModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        sn: str = None,
        team_code: str = None,
        user_id: str = None,
    ):
        self.max_results = max_results
        self.next_token = next_token
        self.sn = sn
        self.team_code = team_code
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.sn is not None:
            result['sn'] = self.sn
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class ListDeviceResponseBodyResult(TeaModel):
    def __init__(
        self,
        bind_timestamp: int = None,
        sn: str = None,
        team_code: str = None,
        user_id: str = None,
    ):
        self.bind_timestamp = bind_timestamp
        self.sn = sn
        self.team_code = team_code
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bind_timestamp is not None:
            result['bindTimestamp'] = self.bind_timestamp
        if self.sn is not None:
            result['sn'] = self.sn
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindTimestamp') is not None:
            self.bind_timestamp = m.get('bindTimestamp')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class ListDeviceResponseBody(TeaModel):
    def __init__(
        self,
        next_token: str = None,
        result: List[ListDeviceResponseBodyResult] = None,
        total_count: int = None,
    ):
        self.next_token = next_token
        self.result = result
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = ListDeviceResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class ListDeviceResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListDeviceResponseBody = None,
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
            temp_model = ListDeviceResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListDeviceRecordingDurationHeaders(TeaModel):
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


class ListDeviceRecordingDurationRequest(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        max_results: int = None,
        next_token: str = None,
        sn: str = None,
        start_time: int = None,
        team_code: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.end_time = end_time
        self.max_results = max_results
        self.next_token = next_token
        self.sn = sn
        # This parameter is required.
        self.start_time = start_time
        self.team_code = team_code
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.sn is not None:
            result['sn'] = self.sn
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class ListDeviceRecordingDurationResponseBodyResult(TeaModel):
    def __init__(
        self,
        duration: int = None,
        end_timestamp: int = None,
        record_id: str = None,
        sn: str = None,
        start_timestamp: int = None,
    ):
        self.duration = duration
        self.end_timestamp = end_timestamp
        self.record_id = record_id
        self.sn = sn
        self.start_timestamp = start_timestamp

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.duration is not None:
            result['duration'] = self.duration
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.record_id is not None:
            result['recordId'] = self.record_id
        if self.sn is not None:
            result['sn'] = self.sn
        if self.start_timestamp is not None:
            result['startTimestamp'] = self.start_timestamp
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('startTimestamp') is not None:
            self.start_timestamp = m.get('startTimestamp')
        return self


class ListDeviceRecordingDurationResponseBody(TeaModel):
    def __init__(
        self,
        next_token: str = None,
        result: List[ListDeviceRecordingDurationResponseBodyResult] = None,
        total_count: int = None,
    ):
        self.next_token = next_token
        self.result = result
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = ListDeviceRecordingDurationResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class ListDeviceRecordingDurationResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListDeviceRecordingDurationResponseBody = None,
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
            temp_model = ListDeviceRecordingDurationResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListKanjianDevicesHeaders(TeaModel):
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


class ListKanjianDevicesRequest(TeaModel):
    def __init__(
        self,
        cursor: str = None,
        page_size: int = None,
    ):
        self.cursor = cursor
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.cursor is not None:
            result['cursor'] = self.cursor
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cursor') is not None:
            self.cursor = m.get('cursor')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self


class ListKanjianDevicesResponseBodyResultItems(TeaModel):
    def __init__(
        self,
        bind_user_id: str = None,
        device_name: str = None,
        device_sn: str = None,
    ):
        self.bind_user_id = bind_user_id
        self.device_name = device_name
        self.device_sn = device_sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bind_user_id is not None:
            result['bindUserId'] = self.bind_user_id
        if self.device_name is not None:
            result['deviceName'] = self.device_name
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindUserId') is not None:
            self.bind_user_id = m.get('bindUserId')
        if m.get('deviceName') is not None:
            self.device_name = m.get('deviceName')
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        return self


class ListKanjianDevicesResponseBodyResult(TeaModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[ListKanjianDevicesResponseBodyResultItems] = None,
        next_cursor: str = None,
    ):
        self.has_more = has_more
        self.items = items
        self.next_cursor = next_cursor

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
        if self.has_more is not None:
            result['hasMore'] = self.has_more
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.next_cursor is not None:
            result['nextCursor'] = self.next_cursor
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = ListKanjianDevicesResponseBodyResultItems()
                self.items.append(temp_model.from_map(k))
        if m.get('nextCursor') is not None:
            self.next_cursor = m.get('nextCursor')
        return self


class ListKanjianDevicesResponseBody(TeaModel):
    def __init__(
        self,
        result: ListKanjianDevicesResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = ListKanjianDevicesResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class ListKanjianDevicesResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListKanjianDevicesResponseBody = None,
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
            temp_model = ListKanjianDevicesResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListKanjianRecordsHeaders(TeaModel):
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


class ListKanjianRecordsRequest(TeaModel):
    def __init__(
        self,
        cursor: str = None,
        device_sn: str = None,
        end_time: int = None,
        main_task_id: str = None,
        operator_user_id: str = None,
        page_size: int = None,
        source: str = None,
        start_time: int = None,
    ):
        self.cursor = cursor
        self.device_sn = device_sn
        self.end_time = end_time
        self.main_task_id = main_task_id
        self.operator_user_id = operator_user_id
        self.page_size = page_size
        self.source = source
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.cursor is not None:
            result['cursor'] = self.cursor
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.main_task_id is not None:
            result['mainTaskId'] = self.main_task_id
        if self.operator_user_id is not None:
            result['operatorUserId'] = self.operator_user_id
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.source is not None:
            result['source'] = self.source
        if self.start_time is not None:
            result['startTime'] = self.start_time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cursor') is not None:
            self.cursor = m.get('cursor')
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('mainTaskId') is not None:
            self.main_task_id = m.get('mainTaskId')
        if m.get('operatorUserId') is not None:
            self.operator_user_id = m.get('operatorUserId')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        return self


class ListKanjianRecordsResponseBodyResultItems(TeaModel):
    def __init__(
        self,
        biz_id: str = None,
        creator_name: str = None,
        device_sn: str = None,
        duration: int = None,
        end_time: int = None,
        gmt_create: int = None,
        main_task_id: str = None,
        main_task_title: str = None,
        media_url: str = None,
        reason: str = None,
        record_id: str = None,
        source: str = None,
        start_time: int = None,
        status: str = None,
        thumbnail_url: str = None,
        title: str = None,
        upload_progress: int = None,
    ):
        self.biz_id = biz_id
        self.creator_name = creator_name
        self.device_sn = device_sn
        self.duration = duration
        self.end_time = end_time
        self.gmt_create = gmt_create
        self.main_task_id = main_task_id
        self.main_task_title = main_task_title
        self.media_url = media_url
        self.reason = reason
        self.record_id = record_id
        self.source = source
        self.start_time = start_time
        self.status = status
        self.thumbnail_url = thumbnail_url
        self.title = title
        self.upload_progress = upload_progress

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_id is not None:
            result['bizId'] = self.biz_id
        if self.creator_name is not None:
            result['creatorName'] = self.creator_name
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        if self.duration is not None:
            result['duration'] = self.duration
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create
        if self.main_task_id is not None:
            result['mainTaskId'] = self.main_task_id
        if self.main_task_title is not None:
            result['mainTaskTitle'] = self.main_task_title
        if self.media_url is not None:
            result['mediaUrl'] = self.media_url
        if self.reason is not None:
            result['reason'] = self.reason
        if self.record_id is not None:
            result['recordId'] = self.record_id
        if self.source is not None:
            result['source'] = self.source
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.status is not None:
            result['status'] = self.status
        if self.thumbnail_url is not None:
            result['thumbnailUrl'] = self.thumbnail_url
        if self.title is not None:
            result['title'] = self.title
        if self.upload_progress is not None:
            result['uploadProgress'] = self.upload_progress
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizId') is not None:
            self.biz_id = m.get('bizId')
        if m.get('creatorName') is not None:
            self.creator_name = m.get('creatorName')
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')
        if m.get('mainTaskId') is not None:
            self.main_task_id = m.get('mainTaskId')
        if m.get('mainTaskTitle') is not None:
            self.main_task_title = m.get('mainTaskTitle')
        if m.get('mediaUrl') is not None:
            self.media_url = m.get('mediaUrl')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        if m.get('source') is not None:
            self.source = m.get('source')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('thumbnailUrl') is not None:
            self.thumbnail_url = m.get('thumbnailUrl')
        if m.get('title') is not None:
            self.title = m.get('title')
        if m.get('uploadProgress') is not None:
            self.upload_progress = m.get('uploadProgress')
        return self


class ListKanjianRecordsResponseBodyResult(TeaModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[ListKanjianRecordsResponseBodyResultItems] = None,
        next_cursor: str = None,
    ):
        self.has_more = has_more
        self.items = items
        self.next_cursor = next_cursor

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
        if self.has_more is not None:
            result['hasMore'] = self.has_more
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.next_cursor is not None:
            result['nextCursor'] = self.next_cursor
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = ListKanjianRecordsResponseBodyResultItems()
                self.items.append(temp_model.from_map(k))
        if m.get('nextCursor') is not None:
            self.next_cursor = m.get('nextCursor')
        return self


class ListKanjianRecordsResponseBody(TeaModel):
    def __init__(
        self,
        result: ListKanjianRecordsResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = ListKanjianRecordsResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class ListKanjianRecordsResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListKanjianRecordsResponseBody = None,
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
            temp_model = ListKanjianRecordsResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListKanjianTasksHeaders(TeaModel):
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


class ListKanjianTasksRequest(TeaModel):
    def __init__(
        self,
        cursor: str = None,
        page_size: int = None,
    ):
        self.cursor = cursor
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.cursor is not None:
            result['cursor'] = self.cursor
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cursor') is not None:
            self.cursor = m.get('cursor')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        return self


class ListKanjianTasksResponseBodyResultItemsReportFieldsOptions(TeaModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
    ):
        self.description = description
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.description is not None:
            result['description'] = self.description
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class ListKanjianTasksResponseBodyResultItemsReportFields(TeaModel):
    def __init__(
        self,
        id: str = None,
        label: str = None,
        list_visible: bool = None,
        options: List[ListKanjianTasksResponseBodyResultItemsReportFieldsOptions] = None,
        requirement: str = None,
        type: str = None,
    ):
        self.id = id
        self.label = label
        self.list_visible = list_visible
        self.options = options
        self.requirement = requirement
        self.type = type

    def validate(self):
        if self.options:
            for k in self.options:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.id is not None:
            result['id'] = self.id
        if self.label is not None:
            result['label'] = self.label
        if self.list_visible is not None:
            result['listVisible'] = self.list_visible
        result['options'] = []
        if self.options is not None:
            for k in self.options:
                result['options'].append(k.to_map() if k else None)
        if self.requirement is not None:
            result['requirement'] = self.requirement
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('label') is not None:
            self.label = m.get('label')
        if m.get('listVisible') is not None:
            self.list_visible = m.get('listVisible')
        self.options = []
        if m.get('options') is not None:
            for k in m.get('options'):
                temp_model = ListKanjianTasksResponseBodyResultItemsReportFieldsOptions()
                self.options.append(temp_model.from_map(k))
        if m.get('requirement') is not None:
            self.requirement = m.get('requirement')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class ListKanjianTasksResponseBodyResultItemsSubTasks(TeaModel):
    def __init__(
        self,
        instruction: str = None,
        name: str = None,
        options: List[str] = None,
        task_id: str = None,
        type: str = None,
    ):
        self.instruction = instruction
        self.name = name
        self.options = options
        self.task_id = task_id
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.instruction is not None:
            result['instruction'] = self.instruction
        if self.name is not None:
            result['name'] = self.name
        if self.options is not None:
            result['options'] = self.options
        if self.task_id is not None:
            result['taskId'] = self.task_id
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instruction') is not None:
            self.instruction = m.get('instruction')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('options') is not None:
            self.options = m.get('options')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class ListKanjianTasksResponseBodyResultItems(TeaModel):
    def __init__(
        self,
        admin_user_ids: List[str] = None,
        creator_user_id: str = None,
        description: str = None,
        executor_user_ids: List[str] = None,
        gmt_creation: int = None,
        gmt_modification: int = None,
        name: str = None,
        report_content: str = None,
        report_fields: List[ListKanjianTasksResponseBodyResultItemsReportFields] = None,
        status: str = None,
        sub_tasks: List[ListKanjianTasksResponseBodyResultItemsSubTasks] = None,
        task_id: str = None,
    ):
        self.admin_user_ids = admin_user_ids
        self.creator_user_id = creator_user_id
        self.description = description
        self.executor_user_ids = executor_user_ids
        self.gmt_creation = gmt_creation
        self.gmt_modification = gmt_modification
        self.name = name
        self.report_content = report_content
        self.report_fields = report_fields
        self.status = status
        self.sub_tasks = sub_tasks
        self.task_id = task_id

    def validate(self):
        if self.report_fields:
            for k in self.report_fields:
                if k:
                    k.validate()
        if self.sub_tasks:
            for k in self.sub_tasks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.admin_user_ids is not None:
            result['adminUserIds'] = self.admin_user_ids
        if self.creator_user_id is not None:
            result['creatorUserId'] = self.creator_user_id
        if self.description is not None:
            result['description'] = self.description
        if self.executor_user_ids is not None:
            result['executorUserIds'] = self.executor_user_ids
        if self.gmt_creation is not None:
            result['gmtCreation'] = self.gmt_creation
        if self.gmt_modification is not None:
            result['gmtModification'] = self.gmt_modification
        if self.name is not None:
            result['name'] = self.name
        if self.report_content is not None:
            result['reportContent'] = self.report_content
        result['reportFields'] = []
        if self.report_fields is not None:
            for k in self.report_fields:
                result['reportFields'].append(k.to_map() if k else None)
        if self.status is not None:
            result['status'] = self.status
        result['subTasks'] = []
        if self.sub_tasks is not None:
            for k in self.sub_tasks:
                result['subTasks'].append(k.to_map() if k else None)
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adminUserIds') is not None:
            self.admin_user_ids = m.get('adminUserIds')
        if m.get('creatorUserId') is not None:
            self.creator_user_id = m.get('creatorUserId')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('executorUserIds') is not None:
            self.executor_user_ids = m.get('executorUserIds')
        if m.get('gmtCreation') is not None:
            self.gmt_creation = m.get('gmtCreation')
        if m.get('gmtModification') is not None:
            self.gmt_modification = m.get('gmtModification')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('reportContent') is not None:
            self.report_content = m.get('reportContent')
        self.report_fields = []
        if m.get('reportFields') is not None:
            for k in m.get('reportFields'):
                temp_model = ListKanjianTasksResponseBodyResultItemsReportFields()
                self.report_fields.append(temp_model.from_map(k))
        if m.get('status') is not None:
            self.status = m.get('status')
        self.sub_tasks = []
        if m.get('subTasks') is not None:
            for k in m.get('subTasks'):
                temp_model = ListKanjianTasksResponseBodyResultItemsSubTasks()
                self.sub_tasks.append(temp_model.from_map(k))
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class ListKanjianTasksResponseBodyResult(TeaModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[ListKanjianTasksResponseBodyResultItems] = None,
        next_cursor: str = None,
    ):
        self.has_more = has_more
        self.items = items
        self.next_cursor = next_cursor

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
        if self.has_more is not None:
            result['hasMore'] = self.has_more
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.next_cursor is not None:
            result['nextCursor'] = self.next_cursor
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = ListKanjianTasksResponseBodyResultItems()
                self.items.append(temp_model.from_map(k))
        if m.get('nextCursor') is not None:
            self.next_cursor = m.get('nextCursor')
        return self


class ListKanjianTasksResponseBody(TeaModel):
    def __init__(
        self,
        result: ListKanjianTasksResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = ListKanjianTasksResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class ListKanjianTasksResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListKanjianTasksResponseBody = None,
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
            temp_model = ListKanjianTasksResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListServiceRecordHeaders(TeaModel):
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


class ListServiceRecordRequest(TeaModel):
    def __init__(
        self,
        customer_id: str = None,
        end_time: int = None,
        max_results: int = None,
        next_token: str = None,
        order_no: str = None,
        start_time: int = None,
        team_code: str = None,
        user_id: str = None,
    ):
        self.customer_id = customer_id
        self.end_time = end_time
        self.max_results = max_results
        self.next_token = next_token
        self.order_no = order_no
        self.start_time = start_time
        self.team_code = team_code
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.customer_id is not None:
            result['customerId'] = self.customer_id
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.order_no is not None:
            result['orderNo'] = self.order_no
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('customerId') is not None:
            self.customer_id = m.get('customerId')
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('orderNo') is not None:
            self.order_no = m.get('orderNo')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class ListServiceRecordResponseBodyResultSceneInfo(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class ListServiceRecordResponseBodyResultTeam(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class ListServiceRecordResponseBodyResultUser(TeaModel):
    def __init__(
        self,
        name: str = None,
        user_id: str = None,
    ):
        self.name = name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class ListServiceRecordResponseBodyResult(TeaModel):
    def __init__(
        self,
        customer_id: str = None,
        device_sn: str = None,
        duration: str = None,
        end_timestamp: int = None,
        order_no: str = None,
        out_biz_data: str = None,
        quality_inspection_score: int = None,
        record_id: str = None,
        scene_info: ListServiceRecordResponseBodyResultSceneInfo = None,
        start_timestamp: int = None,
        team: ListServiceRecordResponseBodyResultTeam = None,
        user: ListServiceRecordResponseBodyResultUser = None,
        valid: bool = None,
    ):
        self.customer_id = customer_id
        self.device_sn = device_sn
        self.duration = duration
        self.end_timestamp = end_timestamp
        self.order_no = order_no
        self.out_biz_data = out_biz_data
        self.quality_inspection_score = quality_inspection_score
        self.record_id = record_id
        self.scene_info = scene_info
        self.start_timestamp = start_timestamp
        self.team = team
        self.user = user
        self.valid = valid

    def validate(self):
        if self.scene_info:
            self.scene_info.validate()
        if self.team:
            self.team.validate()
        if self.user:
            self.user.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.customer_id is not None:
            result['customerId'] = self.customer_id
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        if self.duration is not None:
            result['duration'] = self.duration
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.order_no is not None:
            result['orderNo'] = self.order_no
        if self.out_biz_data is not None:
            result['outBizData'] = self.out_biz_data
        if self.quality_inspection_score is not None:
            result['qualityInspectionScore'] = self.quality_inspection_score
        if self.record_id is not None:
            result['recordId'] = self.record_id
        if self.scene_info is not None:
            result['sceneInfo'] = self.scene_info.to_map()
        if self.start_timestamp is not None:
            result['startTimestamp'] = self.start_timestamp
        if self.team is not None:
            result['team'] = self.team.to_map()
        if self.user is not None:
            result['user'] = self.user.to_map()
        if self.valid is not None:
            result['valid'] = self.valid
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('customerId') is not None:
            self.customer_id = m.get('customerId')
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('orderNo') is not None:
            self.order_no = m.get('orderNo')
        if m.get('outBizData') is not None:
            self.out_biz_data = m.get('outBizData')
        if m.get('qualityInspectionScore') is not None:
            self.quality_inspection_score = m.get('qualityInspectionScore')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        if m.get('sceneInfo') is not None:
            temp_model = ListServiceRecordResponseBodyResultSceneInfo()
            self.scene_info = temp_model.from_map(m['sceneInfo'])
        if m.get('startTimestamp') is not None:
            self.start_timestamp = m.get('startTimestamp')
        if m.get('team') is not None:
            temp_model = ListServiceRecordResponseBodyResultTeam()
            self.team = temp_model.from_map(m['team'])
        if m.get('user') is not None:
            temp_model = ListServiceRecordResponseBodyResultUser()
            self.user = temp_model.from_map(m['user'])
        if m.get('valid') is not None:
            self.valid = m.get('valid')
        return self


class ListServiceRecordResponseBody(TeaModel):
    def __init__(
        self,
        next_token: str = None,
        result: List[ListServiceRecordResponseBodyResult] = None,
        total_count: int = None,
    ):
        self.next_token = next_token
        self.result = result
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = ListServiceRecordResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class ListServiceRecordResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListServiceRecordResponseBody = None,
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
            temp_model = ListServiceRecordResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListServiceTodoHeaders(TeaModel):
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


class ListServiceTodoRequest(TeaModel):
    def __init__(
        self,
        record_id: str = None,
    ):
        # This parameter is required.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class ListServiceTodoResponseBodyResultExecutors(TeaModel):
    def __init__(
        self,
        name: str = None,
        user_id: str = None,
    ):
        self.name = name
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.name is not None:
            result['name'] = self.name
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class ListServiceTodoResponseBodyResult(TeaModel):
    def __init__(
        self,
        creator: str = None,
        ding_todo_id: str = None,
        executors: List[ListServiceTodoResponseBodyResultExecutors] = None,
        finished: bool = None,
        plan_finish_date: int = None,
        todo_content: str = None,
        uuid: str = None,
    ):
        self.creator = creator
        self.ding_todo_id = ding_todo_id
        self.executors = executors
        self.finished = finished
        self.plan_finish_date = plan_finish_date
        self.todo_content = todo_content
        self.uuid = uuid

    def validate(self):
        if self.executors:
            for k in self.executors:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.creator is not None:
            result['creator'] = self.creator
        if self.ding_todo_id is not None:
            result['dingTodoId'] = self.ding_todo_id
        result['executors'] = []
        if self.executors is not None:
            for k in self.executors:
                result['executors'].append(k.to_map() if k else None)
        if self.finished is not None:
            result['finished'] = self.finished
        if self.plan_finish_date is not None:
            result['planFinishDate'] = self.plan_finish_date
        if self.todo_content is not None:
            result['todoContent'] = self.todo_content
        if self.uuid is not None:
            result['uuid'] = self.uuid
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('creator') is not None:
            self.creator = m.get('creator')
        if m.get('dingTodoId') is not None:
            self.ding_todo_id = m.get('dingTodoId')
        self.executors = []
        if m.get('executors') is not None:
            for k in m.get('executors'):
                temp_model = ListServiceTodoResponseBodyResultExecutors()
                self.executors.append(temp_model.from_map(k))
        if m.get('finished') is not None:
            self.finished = m.get('finished')
        if m.get('planFinishDate') is not None:
            self.plan_finish_date = m.get('planFinishDate')
        if m.get('todoContent') is not None:
            self.todo_content = m.get('todoContent')
        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')
        return self


class ListServiceTodoResponseBody(TeaModel):
    def __init__(
        self,
        result: List[ListServiceTodoResponseBodyResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = ListServiceTodoResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        return self


class ListServiceTodoResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListServiceTodoResponseBody = None,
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
            temp_model = ListServiceTodoResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ListTeamHeaders(TeaModel):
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


class ListTeamRequest(TeaModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
    ):
        self.max_results = max_results
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        return self


class ListTeamResponseBodyResultTagListValueList(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
    ):
        self.code = code
        self.name = name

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class ListTeamResponseBodyResultTagList(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
        value_list: List[ListTeamResponseBodyResultTagListValueList] = None,
    ):
        self.code = code
        self.name = name
        self.value_list = value_list

    def validate(self):
        if self.value_list:
            for k in self.value_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.name is not None:
            result['name'] = self.name
        result['valueList'] = []
        if self.value_list is not None:
            for k in self.value_list:
                result['valueList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        self.value_list = []
        if m.get('valueList') is not None:
            for k in m.get('valueList'):
                temp_model = ListTeamResponseBodyResultTagListValueList()
                self.value_list.append(temp_model.from_map(k))
        return self


class ListTeamResponseBodyResult(TeaModel):
    def __init__(
        self,
        code: str = None,
        name: str = None,
        parent_team_code: str = None,
        tag_list: List[ListTeamResponseBodyResultTagList] = None,
    ):
        self.code = code
        self.name = name
        self.parent_team_code = parent_team_code
        self.tag_list = tag_list

    def validate(self):
        if self.tag_list:
            for k in self.tag_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.code is not None:
            result['code'] = self.code
        if self.name is not None:
            result['name'] = self.name
        if self.parent_team_code is not None:
            result['parentTeamCode'] = self.parent_team_code
        result['tagList'] = []
        if self.tag_list is not None:
            for k in self.tag_list:
                result['tagList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('parentTeamCode') is not None:
            self.parent_team_code = m.get('parentTeamCode')
        self.tag_list = []
        if m.get('tagList') is not None:
            for k in m.get('tagList'):
                temp_model = ListTeamResponseBodyResultTagList()
                self.tag_list.append(temp_model.from_map(k))
        return self


class ListTeamResponseBody(TeaModel):
    def __init__(
        self,
        next_token: str = None,
        result: List[ListTeamResponseBodyResult] = None,
        total_count: int = None,
    ):
        self.next_token = next_token
        self.result = result
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = ListTeamResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class ListTeamResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ListTeamResponseBody = None,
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
            temp_model = ListTeamResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class ManageTeamMemberHeaders(TeaModel):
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


class ManageTeamMemberRequestAddMembers(TeaModel):
    def __init__(
        self,
        admin_user_ids: List[str] = None,
        user_ids: List[str] = None,
    ):
        self.admin_user_ids = admin_user_ids
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.admin_user_ids is not None:
            result['adminUserIds'] = self.admin_user_ids
        if self.user_ids is not None:
            result['userIds'] = self.user_ids
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adminUserIds') is not None:
            self.admin_user_ids = m.get('adminUserIds')
        if m.get('userIds') is not None:
            self.user_ids = m.get('userIds')
        return self


class ManageTeamMemberRequestRemoveMembers(TeaModel):
    def __init__(
        self,
        admin_user_ids: List[str] = None,
        user_ids: List[str] = None,
    ):
        self.admin_user_ids = admin_user_ids
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.admin_user_ids is not None:
            result['adminUserIds'] = self.admin_user_ids
        if self.user_ids is not None:
            result['userIds'] = self.user_ids
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adminUserIds') is not None:
            self.admin_user_ids = m.get('adminUserIds')
        if m.get('userIds') is not None:
            self.user_ids = m.get('userIds')
        return self


class ManageTeamMemberRequest(TeaModel):
    def __init__(
        self,
        add_members: ManageTeamMemberRequestAddMembers = None,
        remove_members: ManageTeamMemberRequestRemoveMembers = None,
        team_code: str = None,
    ):
        self.add_members = add_members
        self.remove_members = remove_members
        # This parameter is required.
        self.team_code = team_code

    def validate(self):
        if self.add_members:
            self.add_members.validate()
        if self.remove_members:
            self.remove_members.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.add_members is not None:
            result['addMembers'] = self.add_members.to_map()
        if self.remove_members is not None:
            result['removeMembers'] = self.remove_members.to_map()
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('addMembers') is not None:
            temp_model = ManageTeamMemberRequestAddMembers()
            self.add_members = temp_model.from_map(m['addMembers'])
        if m.get('removeMembers') is not None:
            temp_model = ManageTeamMemberRequestRemoveMembers()
            self.remove_members = temp_model.from_map(m['removeMembers'])
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        return self


class ManageTeamMemberResponseBody(TeaModel):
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


class ManageTeamMemberResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: ManageTeamMemberResponseBody = None,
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
            temp_model = ManageTeamMemberResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class PageKanjianRecordAnalysisHeaders(TeaModel):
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


class PageKanjianRecordAnalysisRequest(TeaModel):
    def __init__(
        self,
        cursor: str = None,
        page_size: int = None,
        record_id: str = None,
    ):
        self.cursor = cursor
        self.page_size = page_size
        # This parameter is required.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.cursor is not None:
            result['cursor'] = self.cursor
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cursor') is not None:
            self.cursor = m.get('cursor')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class PageKanjianRecordAnalysisResponseBodyResultDetailsItems(TeaModel):
    def __init__(
        self,
        asr_text: str = None,
        description: str = None,
        key_frames: List[str] = None,
        name: str = None,
        result: str = None,
        task_name: str = None,
    ):
        self.asr_text = asr_text
        self.description = description
        self.key_frames = key_frames
        self.name = name
        self.result = result
        self.task_name = task_name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.asr_text is not None:
            result['asrText'] = self.asr_text
        if self.description is not None:
            result['description'] = self.description
        if self.key_frames is not None:
            result['keyFrames'] = self.key_frames
        if self.name is not None:
            result['name'] = self.name
        if self.result is not None:
            result['result'] = self.result
        if self.task_name is not None:
            result['taskName'] = self.task_name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('asrText') is not None:
            self.asr_text = m.get('asrText')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('keyFrames') is not None:
            self.key_frames = m.get('keyFrames')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('result') is not None:
            self.result = m.get('result')
        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')
        return self


class PageKanjianRecordAnalysisResponseBodyResultDetails(TeaModel):
    def __init__(
        self,
        items: List[PageKanjianRecordAnalysisResponseBodyResultDetailsItems] = None,
        timestamp_ms: int = None,
    ):
        self.items = items
        self.timestamp_ms = timestamp_ms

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
        result['items'] = []
        if self.items is not None:
            for k in self.items:
                result['items'].append(k.to_map() if k else None)
        if self.timestamp_ms is not None:
            result['timestampMs'] = self.timestamp_ms
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('items') is not None:
            for k in m.get('items'):
                temp_model = PageKanjianRecordAnalysisResponseBodyResultDetailsItems()
                self.items.append(temp_model.from_map(k))
        if m.get('timestampMs') is not None:
            self.timestamp_ms = m.get('timestampMs')
        return self


class PageKanjianRecordAnalysisResponseBodyResult(TeaModel):
    def __init__(
        self,
        details: List[PageKanjianRecordAnalysisResponseBodyResultDetails] = None,
        execution_id: str = None,
        has_more: bool = None,
        next_cursor: str = None,
        record_id: str = None,
    ):
        self.details = details
        self.execution_id = execution_id
        self.has_more = has_more
        self.next_cursor = next_cursor
        self.record_id = record_id

    def validate(self):
        if self.details:
            for k in self.details:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['details'] = []
        if self.details is not None:
            for k in self.details:
                result['details'].append(k.to_map() if k else None)
        if self.execution_id is not None:
            result['executionId'] = self.execution_id
        if self.has_more is not None:
            result['hasMore'] = self.has_more
        if self.next_cursor is not None:
            result['nextCursor'] = self.next_cursor
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.details = []
        if m.get('details') is not None:
            for k in m.get('details'):
                temp_model = PageKanjianRecordAnalysisResponseBodyResultDetails()
                self.details.append(temp_model.from_map(k))
        if m.get('executionId') is not None:
            self.execution_id = m.get('executionId')
        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')
        if m.get('nextCursor') is not None:
            self.next_cursor = m.get('nextCursor')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class PageKanjianRecordAnalysisResponseBody(TeaModel):
    def __init__(
        self,
        result: PageKanjianRecordAnalysisResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = PageKanjianRecordAnalysisResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class PageKanjianRecordAnalysisResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: PageKanjianRecordAnalysisResponseBody = None,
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
            temp_model = PageKanjianRecordAnalysisResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class PageKanjianRecordProcessHeaders(TeaModel):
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


class PageKanjianRecordProcessRequest(TeaModel):
    def __init__(
        self,
        cursor: str = None,
        page_size: int = None,
        record_id: str = None,
    ):
        self.cursor = cursor
        self.page_size = page_size
        # This parameter is required.
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.cursor is not None:
            result['cursor'] = self.cursor
        if self.page_size is not None:
            result['pageSize'] = self.page_size
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cursor') is not None:
            self.cursor = m.get('cursor')
        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class PageKanjianRecordProcessResponseBodyResultEventsImages(TeaModel):
    def __init__(
        self,
        timestamp: int = None,
        url: str = None,
    ):
        self.timestamp = timestamp
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.timestamp is not None:
            result['timestamp'] = self.timestamp
        if self.url is not None:
            result['url'] = self.url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')
        if m.get('url') is not None:
            self.url = m.get('url')
        return self


class PageKanjianRecordProcessResponseBodyResultEvents(TeaModel):
    def __init__(
        self,
        attention_priority: str = None,
        chapter_title: str = None,
        description: str = None,
        event_id: str = None,
        images: List[PageKanjianRecordProcessResponseBodyResultEventsImages] = None,
        key_frame_ms: int = None,
        parent_segment_id: str = None,
        subject_label: str = None,
        timestamp_end_ms: int = None,
        timestamp_start_ms: int = None,
    ):
        self.attention_priority = attention_priority
        self.chapter_title = chapter_title
        self.description = description
        self.event_id = event_id
        self.images = images
        self.key_frame_ms = key_frame_ms
        self.parent_segment_id = parent_segment_id
        self.subject_label = subject_label
        self.timestamp_end_ms = timestamp_end_ms
        self.timestamp_start_ms = timestamp_start_ms

    def validate(self):
        if self.images:
            for k in self.images:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.attention_priority is not None:
            result['attentionPriority'] = self.attention_priority
        if self.chapter_title is not None:
            result['chapterTitle'] = self.chapter_title
        if self.description is not None:
            result['description'] = self.description
        if self.event_id is not None:
            result['eventId'] = self.event_id
        result['images'] = []
        if self.images is not None:
            for k in self.images:
                result['images'].append(k.to_map() if k else None)
        if self.key_frame_ms is not None:
            result['keyFrameMs'] = self.key_frame_ms
        if self.parent_segment_id is not None:
            result['parentSegmentId'] = self.parent_segment_id
        if self.subject_label is not None:
            result['subjectLabel'] = self.subject_label
        if self.timestamp_end_ms is not None:
            result['timestampEndMs'] = self.timestamp_end_ms
        if self.timestamp_start_ms is not None:
            result['timestampStartMs'] = self.timestamp_start_ms
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attentionPriority') is not None:
            self.attention_priority = m.get('attentionPriority')
        if m.get('chapterTitle') is not None:
            self.chapter_title = m.get('chapterTitle')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('eventId') is not None:
            self.event_id = m.get('eventId')
        self.images = []
        if m.get('images') is not None:
            for k in m.get('images'):
                temp_model = PageKanjianRecordProcessResponseBodyResultEventsImages()
                self.images.append(temp_model.from_map(k))
        if m.get('keyFrameMs') is not None:
            self.key_frame_ms = m.get('keyFrameMs')
        if m.get('parentSegmentId') is not None:
            self.parent_segment_id = m.get('parentSegmentId')
        if m.get('subjectLabel') is not None:
            self.subject_label = m.get('subjectLabel')
        if m.get('timestampEndMs') is not None:
            self.timestamp_end_ms = m.get('timestampEndMs')
        if m.get('timestampStartMs') is not None:
            self.timestamp_start_ms = m.get('timestampStartMs')
        return self


class PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals(TeaModel):
    def __init__(
        self,
        end_ms: int = None,
        start_ms: int = None,
    ):
        self.end_ms = end_ms
        self.start_ms = start_ms

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_ms is not None:
            result['endMs'] = self.end_ms
        if self.start_ms is not None:
            result['startMs'] = self.start_ms
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endMs') is not None:
            self.end_ms = m.get('endMs')
        if m.get('startMs') is not None:
            self.start_ms = m.get('startMs')
        return self


class PageKanjianRecordProcessResponseBodyResultSegments(TeaModel):
    def __init__(
        self,
        child_event_ids: List[str] = None,
        description: str = None,
        segment_area: str = None,
        segment_id: str = None,
        time_intervals: List[PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals] = None,
    ):
        self.child_event_ids = child_event_ids
        self.description = description
        self.segment_area = segment_area
        self.segment_id = segment_id
        self.time_intervals = time_intervals

    def validate(self):
        if self.time_intervals:
            for k in self.time_intervals:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.child_event_ids is not None:
            result['childEventIds'] = self.child_event_ids
        if self.description is not None:
            result['description'] = self.description
        if self.segment_area is not None:
            result['segmentArea'] = self.segment_area
        if self.segment_id is not None:
            result['segmentId'] = self.segment_id
        result['timeIntervals'] = []
        if self.time_intervals is not None:
            for k in self.time_intervals:
                result['timeIntervals'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('childEventIds') is not None:
            self.child_event_ids = m.get('childEventIds')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('segmentArea') is not None:
            self.segment_area = m.get('segmentArea')
        if m.get('segmentId') is not None:
            self.segment_id = m.get('segmentId')
        self.time_intervals = []
        if m.get('timeIntervals') is not None:
            for k in m.get('timeIntervals'):
                temp_model = PageKanjianRecordProcessResponseBodyResultSegmentsTimeIntervals()
                self.time_intervals.append(temp_model.from_map(k))
        return self


class PageKanjianRecordProcessResponseBodyResult(TeaModel):
    def __init__(
        self,
        events: List[PageKanjianRecordProcessResponseBodyResultEvents] = None,
        execution_id: str = None,
        has_more: bool = None,
        next_cursor: str = None,
        record_id: str = None,
        segments: List[PageKanjianRecordProcessResponseBodyResultSegments] = None,
    ):
        self.events = events
        self.execution_id = execution_id
        self.has_more = has_more
        self.next_cursor = next_cursor
        self.record_id = record_id
        self.segments = segments

    def validate(self):
        if self.events:
            for k in self.events:
                if k:
                    k.validate()
        if self.segments:
            for k in self.segments:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['events'] = []
        if self.events is not None:
            for k in self.events:
                result['events'].append(k.to_map() if k else None)
        if self.execution_id is not None:
            result['executionId'] = self.execution_id
        if self.has_more is not None:
            result['hasMore'] = self.has_more
        if self.next_cursor is not None:
            result['nextCursor'] = self.next_cursor
        if self.record_id is not None:
            result['recordId'] = self.record_id
        result['segments'] = []
        if self.segments is not None:
            for k in self.segments:
                result['segments'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.events = []
        if m.get('events') is not None:
            for k in m.get('events'):
                temp_model = PageKanjianRecordProcessResponseBodyResultEvents()
                self.events.append(temp_model.from_map(k))
        if m.get('executionId') is not None:
            self.execution_id = m.get('executionId')
        if m.get('hasMore') is not None:
            self.has_more = m.get('hasMore')
        if m.get('nextCursor') is not None:
            self.next_cursor = m.get('nextCursor')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        self.segments = []
        if m.get('segments') is not None:
            for k in m.get('segments'):
                temp_model = PageKanjianRecordProcessResponseBodyResultSegments()
                self.segments.append(temp_model.from_map(k))
        return self


class PageKanjianRecordProcessResponseBody(TeaModel):
    def __init__(
        self,
        result: PageKanjianRecordProcessResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = PageKanjianRecordProcessResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class PageKanjianRecordProcessResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: PageKanjianRecordProcessResponseBody = None,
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
            temp_model = PageKanjianRecordProcessResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryAsrTaskHeaders(TeaModel):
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


class QueryAsrTaskRequest(TeaModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        task_id: str = None,
        union_id: str = None,
    ):
        self.max_results = max_results
        self.next_token = next_token
        # This parameter is required.
        self.task_id = task_id
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.task_id is not None:
            result['taskId'] = self.task_id
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class QueryAsrTaskResponseBodyResultResultInfoParagraphListSentenceListWordList(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        start_time: int = None,
        text: str = None,
    ):
        self.end_time = end_time
        self.start_time = start_time
        self.text = text

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.text is not None:
            result['text'] = self.text
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('text') is not None:
            self.text = m.get('text')
        return self


class QueryAsrTaskResponseBodyResultResultInfoParagraphListSentenceList(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        sentence: str = None,
        start_time: int = None,
        word_list: List[QueryAsrTaskResponseBodyResultResultInfoParagraphListSentenceListWordList] = None,
    ):
        self.end_time = end_time
        self.sentence = sentence
        self.start_time = start_time
        self.word_list = word_list

    def validate(self):
        if self.word_list:
            for k in self.word_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.sentence is not None:
            result['sentence'] = self.sentence
        if self.start_time is not None:
            result['startTime'] = self.start_time
        result['wordList'] = []
        if self.word_list is not None:
            for k in self.word_list:
                result['wordList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('sentence') is not None:
            self.sentence = m.get('sentence')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        self.word_list = []
        if m.get('wordList') is not None:
            for k in m.get('wordList'):
                temp_model = QueryAsrTaskResponseBodyResultResultInfoParagraphListSentenceListWordList()
                self.word_list.append(temp_model.from_map(k))
        return self


class QueryAsrTaskResponseBodyResultResultInfoParagraphList(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        paragraph: str = None,
        sentence_list: List[QueryAsrTaskResponseBodyResultResultInfoParagraphListSentenceList] = None,
        speaker_id: str = None,
        start_time: int = None,
    ):
        self.end_time = end_time
        self.paragraph = paragraph
        self.sentence_list = sentence_list
        self.speaker_id = speaker_id
        self.start_time = start_time

    def validate(self):
        if self.sentence_list:
            for k in self.sentence_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.paragraph is not None:
            result['paragraph'] = self.paragraph
        result['sentenceList'] = []
        if self.sentence_list is not None:
            for k in self.sentence_list:
                result['sentenceList'].append(k.to_map() if k else None)
        if self.speaker_id is not None:
            result['speakerId'] = self.speaker_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('paragraph') is not None:
            self.paragraph = m.get('paragraph')
        self.sentence_list = []
        if m.get('sentenceList') is not None:
            for k in m.get('sentenceList'):
                temp_model = QueryAsrTaskResponseBodyResultResultInfoParagraphListSentenceList()
                self.sentence_list.append(temp_model.from_map(k))
        if m.get('speakerId') is not None:
            self.speaker_id = m.get('speakerId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        return self


class QueryAsrTaskResponseBodyResultResultInfo(TeaModel):
    def __init__(
        self,
        paragraph_list: List[QueryAsrTaskResponseBodyResultResultInfoParagraphList] = None,
    ):
        self.paragraph_list = paragraph_list

    def validate(self):
        if self.paragraph_list:
            for k in self.paragraph_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['paragraphList'] = []
        if self.paragraph_list is not None:
            for k in self.paragraph_list:
                result['paragraphList'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.paragraph_list = []
        if m.get('paragraphList') is not None:
            for k in m.get('paragraphList'):
                temp_model = QueryAsrTaskResponseBodyResultResultInfoParagraphList()
                self.paragraph_list.append(temp_model.from_map(k))
        return self


class QueryAsrTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        biz_key: str = None,
        next_token: str = None,
        result_info: QueryAsrTaskResponseBodyResultResultInfo = None,
        task_id: str = None,
        task_status: str = None,
    ):
        self.biz_key = biz_key
        self.next_token = next_token
        self.result_info = result_info
        self.task_id = task_id
        self.task_status = task_status

    def validate(self):
        if self.result_info:
            self.result_info.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_key is not None:
            result['bizKey'] = self.biz_key
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.result_info is not None:
            result['resultInfo'] = self.result_info.to_map()
        if self.task_id is not None:
            result['taskId'] = self.task_id
        if self.task_status is not None:
            result['taskStatus'] = self.task_status
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizKey') is not None:
            self.biz_key = m.get('bizKey')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('resultInfo') is not None:
            temp_model = QueryAsrTaskResponseBodyResultResultInfo()
            self.result_info = temp_model.from_map(m['resultInfo'])
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')
        return self


class QueryAsrTaskResponseBody(TeaModel):
    def __init__(
        self,
        error_code: str = None,
        error_msg: str = None,
        result: QueryAsrTaskResponseBodyResult = None,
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
            temp_model = QueryAsrTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class QueryAsrTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryAsrTaskResponseBody = None,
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
            temp_model = QueryAsrTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryAudioFileHeaders(TeaModel):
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


class QueryAudioFileRequest(TeaModel):
    def __init__(
        self,
        device_type: str = None,
        end_timestamp: int = None,
        max_results: int = None,
        next_token: str = None,
        sn: str = None,
        start_timestamp: int = None,
    ):
        # This parameter is required.
        self.device_type = device_type
        self.end_timestamp = end_timestamp
        self.max_results = max_results
        self.next_token = next_token
        # This parameter is required.
        self.sn = sn
        self.start_timestamp = start_timestamp

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_type is not None:
            result['deviceType'] = self.device_type
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.sn is not None:
            result['sn'] = self.sn
        if self.start_timestamp is not None:
            result['startTimestamp'] = self.start_timestamp
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceType') is not None:
            self.device_type = m.get('deviceType')
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('startTimestamp') is not None:
            self.start_timestamp = m.get('startTimestamp')
        return self


class QueryAudioFileResponseBodyResult(TeaModel):
    def __init__(
        self,
        attributes: Dict[str, Any] = None,
        create_time: int = None,
        creator_user_id: str = None,
        duration: int = None,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        sn: str = None,
    ):
        self.attributes = attributes
        self.create_time = create_time
        self.creator_user_id = creator_user_id
        self.duration = duration
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.sn = sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.attributes is not None:
            result['attributes'] = self.attributes
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.creator_user_id is not None:
            result['creatorUserId'] = self.creator_user_id
        if self.duration is not None:
            result['duration'] = self.duration
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('creatorUserId') is not None:
            self.creator_user_id = m.get('creatorUserId')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class QueryAudioFileResponseBody(TeaModel):
    def __init__(
        self,
        next_token: str = None,
        result: List[QueryAudioFileResponseBodyResult] = None,
        total_count: int = None,
    ):
        self.next_token = next_token
        self.result = result
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = QueryAudioFileResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class QueryAudioFileResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryAudioFileResponseBody = None,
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
            temp_model = QueryAudioFileResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryDeviceDetailHeaders(TeaModel):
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


class QueryDeviceDetailRequest(TeaModel):
    def __init__(
        self,
        device_type: str = None,
        sn_list: List[str] = None,
    ):
        # This parameter is required.
        self.device_type = device_type
        # This parameter is required.
        self.sn_list = sn_list

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_type is not None:
            result['deviceType'] = self.device_type
        if self.sn_list is not None:
            result['snList'] = self.sn_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceType') is not None:
            self.device_type = m.get('deviceType')
        if m.get('snList') is not None:
            self.sn_list = m.get('snList')
        return self


class QueryDeviceDetailResponseBodyResult(TeaModel):
    def __init__(
        self,
        bind_timestamp: int = None,
        device_name: str = None,
        sn: str = None,
        user_id: str = None,
    ):
        self.bind_timestamp = bind_timestamp
        self.device_name = device_name
        self.sn = sn
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.bind_timestamp is not None:
            result['bindTimestamp'] = self.bind_timestamp
        if self.device_name is not None:
            result['deviceName'] = self.device_name
        if self.sn is not None:
            result['sn'] = self.sn
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindTimestamp') is not None:
            self.bind_timestamp = m.get('bindTimestamp')
        if m.get('deviceName') is not None:
            self.device_name = m.get('deviceName')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QueryDeviceDetailResponseBody(TeaModel):
    def __init__(
        self,
        result: List[QueryDeviceDetailResponseBodyResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = QueryDeviceDetailResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        return self


class QueryDeviceDetailResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryDeviceDetailResponseBody = None,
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
            temp_model = QueryDeviceDetailResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryDeviceStatusHeaders(TeaModel):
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


class QueryDeviceStatusRequest(TeaModel):
    def __init__(
        self,
        device_type: str = None,
        sn_list: List[str] = None,
    ):
        # This parameter is required.
        self.device_type = device_type
        # This parameter is required.
        self.sn_list = sn_list

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_type is not None:
            result['deviceType'] = self.device_type
        if self.sn_list is not None:
            result['snList'] = self.sn_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceType') is not None:
            self.device_type = m.get('deviceType')
        if m.get('snList') is not None:
            self.sn_list = m.get('snList')
        return self


class QueryDeviceStatusResponseBodyResultBattery(TeaModel):
    def __init__(
        self,
        timestamp: int = None,
        value: int = None,
    ):
        self.timestamp = timestamp
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.timestamp is not None:
            result['timestamp'] = self.timestamp
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class QueryDeviceStatusResponseBodyResultFirmware(TeaModel):
    def __init__(
        self,
        timestamp: int = None,
        value: str = None,
    ):
        self.timestamp = timestamp
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.timestamp is not None:
            result['timestamp'] = self.timestamp
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class QueryDeviceStatusResponseBodyResultRecordingStartTime(TeaModel):
    def __init__(
        self,
        timestamp: int = None,
        value: int = None,
    ):
        self.timestamp = timestamp
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.timestamp is not None:
            result['timestamp'] = self.timestamp
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class QueryDeviceStatusResponseBodyResultStatus(TeaModel):
    def __init__(
        self,
        timestamp: int = None,
        value: str = None,
    ):
        self.timestamp = timestamp
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.timestamp is not None:
            result['timestamp'] = self.timestamp
        if self.value is not None:
            result['value'] = self.value
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('timestamp') is not None:
            self.timestamp = m.get('timestamp')
        if m.get('value') is not None:
            self.value = m.get('value')
        return self


class QueryDeviceStatusResponseBodyResult(TeaModel):
    def __init__(
        self,
        battery: QueryDeviceStatusResponseBodyResultBattery = None,
        firmware: QueryDeviceStatusResponseBodyResultFirmware = None,
        recording_start_time: QueryDeviceStatusResponseBodyResultRecordingStartTime = None,
        sn: str = None,
        status: QueryDeviceStatusResponseBodyResultStatus = None,
    ):
        self.battery = battery
        self.firmware = firmware
        self.recording_start_time = recording_start_time
        self.sn = sn
        self.status = status

    def validate(self):
        if self.battery:
            self.battery.validate()
        if self.firmware:
            self.firmware.validate()
        if self.recording_start_time:
            self.recording_start_time.validate()
        if self.status:
            self.status.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.battery is not None:
            result['battery'] = self.battery.to_map()
        if self.firmware is not None:
            result['firmware'] = self.firmware.to_map()
        if self.recording_start_time is not None:
            result['recordingStartTime'] = self.recording_start_time.to_map()
        if self.sn is not None:
            result['sn'] = self.sn
        if self.status is not None:
            result['status'] = self.status.to_map()
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('battery') is not None:
            temp_model = QueryDeviceStatusResponseBodyResultBattery()
            self.battery = temp_model.from_map(m['battery'])
        if m.get('firmware') is not None:
            temp_model = QueryDeviceStatusResponseBodyResultFirmware()
            self.firmware = temp_model.from_map(m['firmware'])
        if m.get('recordingStartTime') is not None:
            temp_model = QueryDeviceStatusResponseBodyResultRecordingStartTime()
            self.recording_start_time = temp_model.from_map(m['recordingStartTime'])
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('status') is not None:
            temp_model = QueryDeviceStatusResponseBodyResultStatus()
            self.status = temp_model.from_map(m['status'])
        return self


class QueryDeviceStatusResponseBody(TeaModel):
    def __init__(
        self,
        result: List[QueryDeviceStatusResponseBodyResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = QueryDeviceStatusResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        return self


class QueryDeviceStatusResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryDeviceStatusResponseBody = None,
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
            temp_model = QueryDeviceStatusResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryFileInfoByMinutesIdHeaders(TeaModel):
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


class QueryFileInfoByMinutesIdRequest(TeaModel):
    def __init__(
        self,
        minutes_id: str = None,
    ):
        # This parameter is required.
        self.minutes_id = minutes_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.minutes_id is not None:
            result['minutesId'] = self.minutes_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('minutesId') is not None:
            self.minutes_id = m.get('minutesId')
        return self


class QueryFileInfoByMinutesIdResponseBodyResult(TeaModel):
    def __init__(
        self,
        attributes: Dict[str, Any] = None,
        create_time: int = None,
        creator_user_id: str = None,
        duration: int = None,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        sn: str = None,
    ):
        self.attributes = attributes
        self.create_time = create_time
        self.creator_user_id = creator_user_id
        self.duration = duration
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.sn = sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.attributes is not None:
            result['attributes'] = self.attributes
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.creator_user_id is not None:
            result['creatorUserId'] = self.creator_user_id
        if self.duration is not None:
            result['duration'] = self.duration
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('attributes') is not None:
            self.attributes = m.get('attributes')
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('creatorUserId') is not None:
            self.creator_user_id = m.get('creatorUserId')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class QueryFileInfoByMinutesIdResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryFileInfoByMinutesIdResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryFileInfoByMinutesIdResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class QueryFileInfoByMinutesIdResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryFileInfoByMinutesIdResponseBody = None,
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
            temp_model = QueryFileInfoByMinutesIdResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryRawAudioFileHeaders(TeaModel):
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


class QueryRawAudioFileRequest(TeaModel):
    def __init__(
        self,
        end_timestamp: int = None,
        max_results: int = None,
        next_token: str = None,
        sn: str = None,
        start_timestamp: int = None,
    ):
        self.end_timestamp = end_timestamp
        self.max_results = max_results
        self.next_token = next_token
        # This parameter is required.
        self.sn = sn
        self.start_timestamp = start_timestamp

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_timestamp is not None:
            result['endTimestamp'] = self.end_timestamp
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.sn is not None:
            result['sn'] = self.sn
        if self.start_timestamp is not None:
            result['startTimestamp'] = self.start_timestamp
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTimestamp') is not None:
            self.end_timestamp = m.get('endTimestamp')
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('startTimestamp') is not None:
            self.start_timestamp = m.get('startTimestamp')
        return self


class QueryRawAudioFileResponseBodyResult(TeaModel):
    def __init__(
        self,
        create_time: int = None,
        creator_user_id: str = None,
        duration: int = None,
        file_id: str = None,
        file_name: str = None,
        file_size: int = None,
        sn: str = None,
    ):
        self.create_time = create_time
        self.creator_user_id = creator_user_id
        self.duration = duration
        self.file_id = file_id
        self.file_name = file_name
        self.file_size = file_size
        self.sn = sn

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.create_time is not None:
            result['createTime'] = self.create_time
        if self.creator_user_id is not None:
            result['creatorUserId'] = self.creator_user_id
        if self.duration is not None:
            result['duration'] = self.duration
        if self.file_id is not None:
            result['fileId'] = self.file_id
        if self.file_name is not None:
            result['fileName'] = self.file_name
        if self.file_size is not None:
            result['fileSize'] = self.file_size
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')
        if m.get('creatorUserId') is not None:
            self.creator_user_id = m.get('creatorUserId')
        if m.get('duration') is not None:
            self.duration = m.get('duration')
        if m.get('fileId') is not None:
            self.file_id = m.get('fileId')
        if m.get('fileName') is not None:
            self.file_name = m.get('fileName')
        if m.get('fileSize') is not None:
            self.file_size = m.get('fileSize')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class QueryRawAudioFileResponseBody(TeaModel):
    def __init__(
        self,
        next_token: str = None,
        result: List[QueryRawAudioFileResponseBodyResult] = None,
        total_count: int = None,
    ):
        self.next_token = next_token
        self.result = result
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = QueryRawAudioFileResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class QueryRawAudioFileResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryRawAudioFileResponseBody = None,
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
            temp_model = QueryRawAudioFileResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QuerySalesInsightsHeaders(TeaModel):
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


class QuerySalesInsightsRequest(TeaModel):
    def __init__(
        self,
        analysis_date: str = None,
        user_id_list: List[str] = None,
    ):
        self.analysis_date = analysis_date
        self.user_id_list = user_id_list

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.analysis_date is not None:
            result['analysisDate'] = self.analysis_date
        if self.user_id_list is not None:
            result['userIdList'] = self.user_id_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisDate') is not None:
            self.analysis_date = m.get('analysisDate')
        if m.get('userIdList') is not None:
            self.user_id_list = m.get('userIdList')
        return self


class QuerySalesInsightsShrinkRequest(TeaModel):
    def __init__(
        self,
        analysis_date: str = None,
        user_id_list_shrink: str = None,
    ):
        self.analysis_date = analysis_date
        self.user_id_list_shrink = user_id_list_shrink

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.analysis_date is not None:
            result['analysisDate'] = self.analysis_date
        if self.user_id_list_shrink is not None:
            result['userIdList'] = self.user_id_list_shrink
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisDate') is not None:
            self.analysis_date = m.get('analysisDate')
        if m.get('userIdList') is not None:
            self.user_id_list_shrink = m.get('userIdList')
        return self


class QuerySalesInsightsResponseBodyResultCapabilityRadarDimensions(TeaModel):
    def __init__(
        self,
        label: str = None,
        score: float = None,
    ):
        self.label = label
        self.score = score

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.label is not None:
            result['label'] = self.label
        if self.score is not None:
            result['score'] = self.score
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('label') is not None:
            self.label = m.get('label')
        if m.get('score') is not None:
            self.score = m.get('score')
        return self


class QuerySalesInsightsResponseBodyResultCapabilityRadar(TeaModel):
    def __init__(
        self,
        dimensions: List[QuerySalesInsightsResponseBodyResultCapabilityRadarDimensions] = None,
    ):
        self.dimensions = dimensions

    def validate(self):
        if self.dimensions:
            for k in self.dimensions:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['dimensions'] = []
        if self.dimensions is not None:
            for k in self.dimensions:
                result['dimensions'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.dimensions = []
        if m.get('dimensions') is not None:
            for k in m.get('dimensions'):
                temp_model = QuerySalesInsightsResponseBodyResultCapabilityRadarDimensions()
                self.dimensions.append(temp_model.from_map(k))
        return self


class QuerySalesInsightsResponseBodyResultInsightListCommonSummary(TeaModel):
    def __init__(
        self,
        content: str = None,
        name: str = None,
        priority: str = None,
        priority_text: str = None,
    ):
        self.content = content
        self.name = name
        self.priority = priority
        self.priority_text = priority_text

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.content is not None:
            result['content'] = self.content
        if self.name is not None:
            result['name'] = self.name
        if self.priority is not None:
            result['priority'] = self.priority
        if self.priority_text is not None:
            result['priorityText'] = self.priority_text
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('priority') is not None:
            self.priority = m.get('priority')
        if m.get('priorityText') is not None:
            self.priority_text = m.get('priorityText')
        return self


class QuerySalesInsightsResponseBodyResultInsightList(TeaModel):
    def __init__(
        self,
        common_summary: List[QuerySalesInsightsResponseBodyResultInsightListCommonSummary] = None,
        name: str = None,
    ):
        self.common_summary = common_summary
        self.name = name

    def validate(self):
        if self.common_summary:
            for k in self.common_summary:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['commonSummary'] = []
        if self.common_summary is not None:
            for k in self.common_summary:
                result['commonSummary'].append(k.to_map() if k else None)
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.common_summary = []
        if m.get('commonSummary') is not None:
            for k in m.get('commonSummary'):
                temp_model = QuerySalesInsightsResponseBodyResultInsightListCommonSummary()
                self.common_summary.append(temp_model.from_map(k))
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class QuerySalesInsightsResponseBodyResult(TeaModel):
    def __init__(
        self,
        analysis_date: str = None,
        capability_radar: QuerySalesInsightsResponseBodyResultCapabilityRadar = None,
        insight_list: List[QuerySalesInsightsResponseBodyResultInsightList] = None,
        team_code: str = None,
        user_id: str = None,
    ):
        self.analysis_date = analysis_date
        self.capability_radar = capability_radar
        self.insight_list = insight_list
        self.team_code = team_code
        self.user_id = user_id

    def validate(self):
        if self.capability_radar:
            self.capability_radar.validate()
        if self.insight_list:
            for k in self.insight_list:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.analysis_date is not None:
            result['analysisDate'] = self.analysis_date
        if self.capability_radar is not None:
            result['capabilityRadar'] = self.capability_radar.to_map()
        result['insightList'] = []
        if self.insight_list is not None:
            for k in self.insight_list:
                result['insightList'].append(k.to_map() if k else None)
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisDate') is not None:
            self.analysis_date = m.get('analysisDate')
        if m.get('capabilityRadar') is not None:
            temp_model = QuerySalesInsightsResponseBodyResultCapabilityRadar()
            self.capability_radar = temp_model.from_map(m['capabilityRadar'])
        self.insight_list = []
        if m.get('insightList') is not None:
            for k in m.get('insightList'):
                temp_model = QuerySalesInsightsResponseBodyResultInsightList()
                self.insight_list.append(temp_model.from_map(k))
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QuerySalesInsightsResponseBody(TeaModel):
    def __init__(
        self,
        result: List[QuerySalesInsightsResponseBodyResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = QuerySalesInsightsResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        return self


class QuerySalesInsightsResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QuerySalesInsightsResponseBody = None,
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
            temp_model = QuerySalesInsightsResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryServiceRecordLocationHeaders(TeaModel):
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


class QueryServiceRecordLocationRequest(TeaModel):
    def __init__(
        self,
        location_amount_limit: int = None,
        record_id_list: List[str] = None,
    ):
        self.location_amount_limit = location_amount_limit
        self.record_id_list = record_id_list

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.location_amount_limit is not None:
            result['locationAmountLimit'] = self.location_amount_limit
        if self.record_id_list is not None:
            result['recordIdList'] = self.record_id_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('locationAmountLimit') is not None:
            self.location_amount_limit = m.get('locationAmountLimit')
        if m.get('recordIdList') is not None:
            self.record_id_list = m.get('recordIdList')
        return self


class QueryServiceRecordLocationShrinkRequest(TeaModel):
    def __init__(
        self,
        location_amount_limit: int = None,
        record_id_list_shrink: str = None,
    ):
        self.location_amount_limit = location_amount_limit
        self.record_id_list_shrink = record_id_list_shrink

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.location_amount_limit is not None:
            result['locationAmountLimit'] = self.location_amount_limit
        if self.record_id_list_shrink is not None:
            result['recordIdList'] = self.record_id_list_shrink
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('locationAmountLimit') is not None:
            self.location_amount_limit = m.get('locationAmountLimit')
        if m.get('recordIdList') is not None:
            self.record_id_list_shrink = m.get('recordIdList')
        return self


class QueryServiceRecordLocationResponseBodyResultLocations(TeaModel):
    def __init__(
        self,
        latitude: str = None,
        longitude: str = None,
        time: int = None,
    ):
        self.latitude = latitude
        self.longitude = longitude
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.latitude is not None:
            result['latitude'] = self.latitude
        if self.longitude is not None:
            result['longitude'] = self.longitude
        if self.time is not None:
            result['time'] = self.time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('latitude') is not None:
            self.latitude = m.get('latitude')
        if m.get('longitude') is not None:
            self.longitude = m.get('longitude')
        if m.get('time') is not None:
            self.time = m.get('time')
        return self


class QueryServiceRecordLocationResponseBodyResult(TeaModel):
    def __init__(
        self,
        locations: List[QueryServiceRecordLocationResponseBodyResultLocations] = None,
        record_id: str = None,
    ):
        self.locations = locations
        self.record_id = record_id

    def validate(self):
        if self.locations:
            for k in self.locations:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['locations'] = []
        if self.locations is not None:
            for k in self.locations:
                result['locations'].append(k.to_map() if k else None)
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.locations = []
        if m.get('locations') is not None:
            for k in m.get('locations'):
                temp_model = QueryServiceRecordLocationResponseBodyResultLocations()
                self.locations.append(temp_model.from_map(k))
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class QueryServiceRecordLocationResponseBody(TeaModel):
    def __init__(
        self,
        result: List[QueryServiceRecordLocationResponseBodyResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = QueryServiceRecordLocationResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        return self


class QueryServiceRecordLocationResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryServiceRecordLocationResponseBody = None,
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
            temp_model = QueryServiceRecordLocationResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryStaffStatisticDataHeaders(TeaModel):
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


class QueryStaffStatisticDataRequest(TeaModel):
    def __init__(
        self,
        day: str = None,
        max_results: int = None,
        next_token: str = None,
        team_code: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.day = day
        self.max_results = max_results
        self.next_token = next_token
        self.team_code = team_code
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.day is not None:
            result['day'] = self.day
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('day') is not None:
            self.day = m.get('day')
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QueryStaffStatisticDataResponseBodyResultQualityInspectL1Data(TeaModel):
    def __init__(
        self,
        hit_rate: str = None,
        level_1code: str = None,
        level_1name: str = None,
        record_count: str = None,
        scene_code: str = None,
        total_score: str = None,
    ):
        self.hit_rate = hit_rate
        self.level_1code = level_1code
        self.level_1name = level_1name
        self.record_count = record_count
        self.scene_code = scene_code
        self.total_score = total_score

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.hit_rate is not None:
            result['hitRate'] = self.hit_rate
        if self.level_1code is not None:
            result['level1Code'] = self.level_1code
        if self.level_1name is not None:
            result['level1Name'] = self.level_1name
        if self.record_count is not None:
            result['recordCount'] = self.record_count
        if self.scene_code is not None:
            result['sceneCode'] = self.scene_code
        if self.total_score is not None:
            result['totalScore'] = self.total_score
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('hitRate') is not None:
            self.hit_rate = m.get('hitRate')
        if m.get('level1Code') is not None:
            self.level_1code = m.get('level1Code')
        if m.get('level1Name') is not None:
            self.level_1name = m.get('level1Name')
        if m.get('recordCount') is not None:
            self.record_count = m.get('recordCount')
        if m.get('sceneCode') is not None:
            self.scene_code = m.get('sceneCode')
        if m.get('totalScore') is not None:
            self.total_score = m.get('totalScore')
        return self


class QueryStaffStatisticDataResponseBodyResult(TeaModel):
    def __init__(
        self,
        average_quality_inspection_score_per_service: float = None,
        day: str = None,
        highest_quality_inspection_score: float = None,
        quality_inspect_l1data: List[QueryStaffStatisticDataResponseBodyResultQualityInspectL1Data] = None,
        sale_sop_percentage: Dict[str, Any] = None,
        service_record_count: int = None,
        service_record_with_invalid_count: int = None,
        staff_name: str = None,
        team_code: str = None,
        team_name: str = None,
        total_service_time: int = None,
        user_id: str = None,
    ):
        self.average_quality_inspection_score_per_service = average_quality_inspection_score_per_service
        self.day = day
        self.highest_quality_inspection_score = highest_quality_inspection_score
        self.quality_inspect_l1data = quality_inspect_l1data
        self.sale_sop_percentage = sale_sop_percentage
        self.service_record_count = service_record_count
        self.service_record_with_invalid_count = service_record_with_invalid_count
        self.staff_name = staff_name
        self.team_code = team_code
        self.team_name = team_name
        self.total_service_time = total_service_time
        self.user_id = user_id

    def validate(self):
        if self.quality_inspect_l1data:
            for k in self.quality_inspect_l1data:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.average_quality_inspection_score_per_service is not None:
            result['averageQualityInspectionScorePerService'] = self.average_quality_inspection_score_per_service
        if self.day is not None:
            result['day'] = self.day
        if self.highest_quality_inspection_score is not None:
            result['highestQualityInspectionScore'] = self.highest_quality_inspection_score
        result['qualityInspectL1Data'] = []
        if self.quality_inspect_l1data is not None:
            for k in self.quality_inspect_l1data:
                result['qualityInspectL1Data'].append(k.to_map() if k else None)
        if self.sale_sop_percentage is not None:
            result['saleSopPercentage'] = self.sale_sop_percentage
        if self.service_record_count is not None:
            result['serviceRecordCount'] = self.service_record_count
        if self.service_record_with_invalid_count is not None:
            result['serviceRecordWithInvalidCount'] = self.service_record_with_invalid_count
        if self.staff_name is not None:
            result['staffName'] = self.staff_name
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.team_name is not None:
            result['teamName'] = self.team_name
        if self.total_service_time is not None:
            result['totalServiceTime'] = self.total_service_time
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('averageQualityInspectionScorePerService') is not None:
            self.average_quality_inspection_score_per_service = m.get('averageQualityInspectionScorePerService')
        if m.get('day') is not None:
            self.day = m.get('day')
        if m.get('highestQualityInspectionScore') is not None:
            self.highest_quality_inspection_score = m.get('highestQualityInspectionScore')
        self.quality_inspect_l1data = []
        if m.get('qualityInspectL1Data') is not None:
            for k in m.get('qualityInspectL1Data'):
                temp_model = QueryStaffStatisticDataResponseBodyResultQualityInspectL1Data()
                self.quality_inspect_l1data.append(temp_model.from_map(k))
        if m.get('saleSopPercentage') is not None:
            self.sale_sop_percentage = m.get('saleSopPercentage')
        if m.get('serviceRecordCount') is not None:
            self.service_record_count = m.get('serviceRecordCount')
        if m.get('serviceRecordWithInvalidCount') is not None:
            self.service_record_with_invalid_count = m.get('serviceRecordWithInvalidCount')
        if m.get('staffName') is not None:
            self.staff_name = m.get('staffName')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('teamName') is not None:
            self.team_name = m.get('teamName')
        if m.get('totalServiceTime') is not None:
            self.total_service_time = m.get('totalServiceTime')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QueryStaffStatisticDataResponseBody(TeaModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        result: List[QueryStaffStatisticDataResponseBodyResult] = None,
        success: bool = None,
        total_count: int = None,
    ):
        self.max_results = max_results
        self.next_token = next_token
        self.result = result
        self.success = success
        self.total_count = total_count

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.max_results is not None:
            result['maxResults'] = self.max_results
        if self.next_token is not None:
            result['nextToken'] = self.next_token
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        if self.success is not None:
            result['success'] = self.success
        if self.total_count is not None:
            result['totalCount'] = self.total_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')
        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = QueryStaffStatisticDataResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        if m.get('success') is not None:
            self.success = m.get('success')
        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')
        return self


class QueryStaffStatisticDataResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryStaffStatisticDataResponseBody = None,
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
            temp_model = QueryStaffStatisticDataResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryUserBindDeviceLocationHeaders(TeaModel):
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


class QueryUserBindDeviceLocationRequest(TeaModel):
    def __init__(
        self,
        user_id_list: List[str] = None,
    ):
        self.user_id_list = user_id_list

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.user_id_list is not None:
            result['userIdList'] = self.user_id_list
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('userIdList') is not None:
            self.user_id_list = m.get('userIdList')
        return self


class QueryUserBindDeviceLocationShrinkRequest(TeaModel):
    def __init__(
        self,
        user_id_list_shrink: str = None,
    ):
        self.user_id_list_shrink = user_id_list_shrink

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.user_id_list_shrink is not None:
            result['userIdList'] = self.user_id_list_shrink
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('userIdList') is not None:
            self.user_id_list_shrink = m.get('userIdList')
        return self


class QueryUserBindDeviceLocationResponseBodyResultLatestLocation(TeaModel):
    def __init__(
        self,
        latitude: str = None,
        longitude: str = None,
        time: int = None,
    ):
        self.latitude = latitude
        self.longitude = longitude
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.latitude is not None:
            result['latitude'] = self.latitude
        if self.longitude is not None:
            result['longitude'] = self.longitude
        if self.time is not None:
            result['time'] = self.time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('latitude') is not None:
            self.latitude = m.get('latitude')
        if m.get('longitude') is not None:
            self.longitude = m.get('longitude')
        if m.get('time') is not None:
            self.time = m.get('time')
        return self


class QueryUserBindDeviceLocationResponseBodyResult(TeaModel):
    def __init__(
        self,
        latest_location: QueryUserBindDeviceLocationResponseBodyResultLatestLocation = None,
        sn: str = None,
        user_id: str = None,
    ):
        self.latest_location = latest_location
        self.sn = sn
        self.user_id = user_id

    def validate(self):
        if self.latest_location:
            self.latest_location.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.latest_location is not None:
            result['latestLocation'] = self.latest_location.to_map()
        if self.sn is not None:
            result['sn'] = self.sn
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('latestLocation') is not None:
            temp_model = QueryUserBindDeviceLocationResponseBodyResultLatestLocation()
            self.latest_location = temp_model.from_map(m['latestLocation'])
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QueryUserBindDeviceLocationResponseBody(TeaModel):
    def __init__(
        self,
        result: List[QueryUserBindDeviceLocationResponseBodyResult] = None,
    ):
        self.result = result

    def validate(self):
        if self.result:
            for k in self.result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['result'] = []
        if self.result is not None:
            for k in self.result:
                result['result'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.result = []
        if m.get('result') is not None:
            for k in m.get('result'):
                temp_model = QueryUserBindDeviceLocationResponseBodyResult()
                self.result.append(temp_model.from_map(k))
        return self


class QueryUserBindDeviceLocationResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryUserBindDeviceLocationResponseBody = None,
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
            temp_model = QueryUserBindDeviceLocationResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class QueryUserDeviceLocationHeaders(TeaModel):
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


class QueryUserDeviceLocationRequest(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        sn: str = None,
        start_time: int = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.end_time = end_time
        self.sn = sn
        # This parameter is required.
        self.start_time = start_time
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.sn is not None:
            result['sn'] = self.sn
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class QueryUserDeviceLocationResponseBodyResultDeviceLocationsLocations(TeaModel):
    def __init__(
        self,
        latitude: str = None,
        longitude: str = None,
        time: str = None,
    ):
        self.latitude = latitude
        self.longitude = longitude
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.latitude is not None:
            result['latitude'] = self.latitude
        if self.longitude is not None:
            result['longitude'] = self.longitude
        if self.time is not None:
            result['time'] = self.time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('latitude') is not None:
            self.latitude = m.get('latitude')
        if m.get('longitude') is not None:
            self.longitude = m.get('longitude')
        if m.get('time') is not None:
            self.time = m.get('time')
        return self


class QueryUserDeviceLocationResponseBodyResultDeviceLocations(TeaModel):
    def __init__(
        self,
        locations: List[QueryUserDeviceLocationResponseBodyResultDeviceLocationsLocations] = None,
        sn: str = None,
    ):
        self.locations = locations
        self.sn = sn

    def validate(self):
        if self.locations:
            for k in self.locations:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['locations'] = []
        if self.locations is not None:
            for k in self.locations:
                result['locations'].append(k.to_map() if k else None)
        if self.sn is not None:
            result['sn'] = self.sn
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.locations = []
        if m.get('locations') is not None:
            for k in m.get('locations'):
                temp_model = QueryUserDeviceLocationResponseBodyResultDeviceLocationsLocations()
                self.locations.append(temp_model.from_map(k))
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        return self


class QueryUserDeviceLocationResponseBodyResult(TeaModel):
    def __init__(
        self,
        device_locations: List[QueryUserDeviceLocationResponseBodyResultDeviceLocations] = None,
    ):
        self.device_locations = device_locations

    def validate(self):
        if self.device_locations:
            for k in self.device_locations:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['deviceLocations'] = []
        if self.device_locations is not None:
            for k in self.device_locations:
                result['deviceLocations'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.device_locations = []
        if m.get('deviceLocations') is not None:
            for k in m.get('deviceLocations'):
                temp_model = QueryUserDeviceLocationResponseBodyResultDeviceLocations()
                self.device_locations.append(temp_model.from_map(k))
        return self


class QueryUserDeviceLocationResponseBody(TeaModel):
    def __init__(
        self,
        result: QueryUserDeviceLocationResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = QueryUserDeviceLocationResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class QueryUserDeviceLocationResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: QueryUserDeviceLocationResponseBody = None,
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
            temp_model = QueryUserDeviceLocationResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class StartKanjianRecordingHeaders(TeaModel):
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


class StartKanjianRecordingRequest(TeaModel):
    def __init__(
        self,
        device_sn: str = None,
        main_task_id: str = None,
        operator_user_id: str = None,
        title: str = None,
    ):
        # This parameter is required.
        self.device_sn = device_sn
        self.main_task_id = main_task_id
        # This parameter is required.
        self.operator_user_id = operator_user_id
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.device_sn is not None:
            result['deviceSn'] = self.device_sn
        if self.main_task_id is not None:
            result['mainTaskId'] = self.main_task_id
        if self.operator_user_id is not None:
            result['operatorUserId'] = self.operator_user_id
        if self.title is not None:
            result['title'] = self.title
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceSn') is not None:
            self.device_sn = m.get('deviceSn')
        if m.get('mainTaskId') is not None:
            self.main_task_id = m.get('mainTaskId')
        if m.get('operatorUserId') is not None:
            self.operator_user_id = m.get('operatorUserId')
        if m.get('title') is not None:
            self.title = m.get('title')
        return self


class StartKanjianRecordingResponseBodyResult(TeaModel):
    def __init__(
        self,
        record_id: str = None,
        session_id: str = None,
    ):
        self.record_id = record_id
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_id is not None:
            result['recordId'] = self.record_id
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        return self


class StartKanjianRecordingResponseBody(TeaModel):
    def __init__(
        self,
        result: StartKanjianRecordingResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = StartKanjianRecordingResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class StartKanjianRecordingResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: StartKanjianRecordingResponseBody = None,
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
            temp_model = StartKanjianRecordingResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class StopKanjianRecordingHeaders(TeaModel):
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


class StopKanjianRecordingRequest(TeaModel):
    def __init__(
        self,
        operator_user_id: str = None,
        session_id: str = None,
    ):
        # This parameter is required.
        self.operator_user_id = operator_user_id
        # This parameter is required.
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.operator_user_id is not None:
            result['operatorUserId'] = self.operator_user_id
        if self.session_id is not None:
            result['sessionId'] = self.session_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('operatorUserId') is not None:
            self.operator_user_id = m.get('operatorUserId')
        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')
        return self


class StopKanjianRecordingResponseBodyResult(TeaModel):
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


class StopKanjianRecordingResponseBody(TeaModel):
    def __init__(
        self,
        result: StopKanjianRecordingResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = StopKanjianRecordingResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class StopKanjianRecordingResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: StopKanjianRecordingResponseBody = None,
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
            temp_model = StopKanjianRecordingResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class SubmitAgentTaskHeaders(TeaModel):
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


class SubmitAgentTaskRequest(TeaModel):
    def __init__(
        self,
        agent_code: str = None,
        biz_identify: str = None,
        input: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.agent_code = agent_code
        # This parameter is required.
        self.biz_identify = biz_identify
        # This parameter is required.
        self.input = input
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.agent_code is not None:
            result['agentCode'] = self.agent_code
        if self.biz_identify is not None:
            result['bizIdentify'] = self.biz_identify
        if self.input is not None:
            result['input'] = self.input
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentCode') is not None:
            self.agent_code = m.get('agentCode')
        if m.get('bizIdentify') is not None:
            self.biz_identify = m.get('bizIdentify')
        if m.get('input') is not None:
            self.input = m.get('input')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class SubmitAgentTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        task_id: str = None,
    ):
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class SubmitAgentTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: SubmitAgentTaskResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = SubmitAgentTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class SubmitAgentTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: SubmitAgentTaskResponseBody = None,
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
            temp_model = SubmitAgentTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class SubmitAsrTaskHeaders(TeaModel):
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


class SubmitAsrTaskRequestTranscriptionDiarization(TeaModel):
    def __init__(
        self,
        speaker_count: int = None,
    ):
        self.speaker_count = speaker_count

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.speaker_count is not None:
            result['speakerCount'] = self.speaker_count
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('speakerCount') is not None:
            self.speaker_count = m.get('speakerCount')
        return self


class SubmitAsrTaskRequestTranscription(TeaModel):
    def __init__(
        self,
        diarization: SubmitAsrTaskRequestTranscriptionDiarization = None,
        diarization_enabled: bool = None,
    ):
        self.diarization = diarization
        self.diarization_enabled = diarization_enabled

    def validate(self):
        if self.diarization:
            self.diarization.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.diarization is not None:
            result['diarization'] = self.diarization.to_map()
        if self.diarization_enabled is not None:
            result['diarizationEnabled'] = self.diarization_enabled
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('diarization') is not None:
            temp_model = SubmitAsrTaskRequestTranscriptionDiarization()
            self.diarization = temp_model.from_map(m['diarization'])
        if m.get('diarizationEnabled') is not None:
            self.diarization_enabled = m.get('diarizationEnabled')
        return self


class SubmitAsrTaskRequest(TeaModel):
    def __init__(
        self,
        biz_key: str = None,
        dentry_id: str = None,
        phrases: List[str] = None,
        source_language: str = None,
        space_id: str = None,
        transcription: SubmitAsrTaskRequestTranscription = None,
        union_id: str = None,
    ):
        self.biz_key = biz_key
        # This parameter is required.
        self.dentry_id = dentry_id
        self.phrases = phrases
        # This parameter is required.
        self.source_language = source_language
        # This parameter is required.
        self.space_id = space_id
        self.transcription = transcription
        # This parameter is required.
        self.union_id = union_id

    def validate(self):
        if self.transcription:
            self.transcription.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_key is not None:
            result['bizKey'] = self.biz_key
        if self.dentry_id is not None:
            result['dentryId'] = self.dentry_id
        if self.phrases is not None:
            result['phrases'] = self.phrases
        if self.source_language is not None:
            result['sourceLanguage'] = self.source_language
        if self.space_id is not None:
            result['spaceId'] = self.space_id
        if self.transcription is not None:
            result['transcription'] = self.transcription.to_map()
        if self.union_id is not None:
            result['unionId'] = self.union_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizKey') is not None:
            self.biz_key = m.get('bizKey')
        if m.get('dentryId') is not None:
            self.dentry_id = m.get('dentryId')
        if m.get('phrases') is not None:
            self.phrases = m.get('phrases')
        if m.get('sourceLanguage') is not None:
            self.source_language = m.get('sourceLanguage')
        if m.get('spaceId') is not None:
            self.space_id = m.get('spaceId')
        if m.get('transcription') is not None:
            temp_model = SubmitAsrTaskRequestTranscription()
            self.transcription = temp_model.from_map(m['transcription'])
        if m.get('unionId') is not None:
            self.union_id = m.get('unionId')
        return self


class SubmitAsrTaskResponseBodyResult(TeaModel):
    def __init__(
        self,
        task_id: str = None,
    ):
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class SubmitAsrTaskResponseBody(TeaModel):
    def __init__(
        self,
        error_code: str = None,
        error_msg: str = None,
        result: SubmitAsrTaskResponseBodyResult = None,
        success: str = None,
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
            temp_model = SubmitAsrTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class SubmitAsrTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: SubmitAsrTaskResponseBody = None,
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
            temp_model = SubmitAsrTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class SubmitCustomerSplitDataHeaders(TeaModel):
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


class SubmitCustomerSplitDataRequestSplitParams(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        out_biz_data: str = None,
        start_time: int = None,
    ):
        self.end_time = end_time
        self.out_biz_data = out_biz_data
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.out_biz_data is not None:
            result['outBizData'] = self.out_biz_data
        if self.start_time is not None:
            result['startTime'] = self.start_time
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('outBizData') is not None:
            self.out_biz_data = m.get('outBizData')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        return self


class SubmitCustomerSplitDataRequest(TeaModel):
    def __init__(
        self,
        split_params: List[SubmitCustomerSplitDataRequestSplitParams] = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.split_params = split_params
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        if self.split_params:
            for k in self.split_params:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['splitParams'] = []
        if self.split_params is not None:
            for k in self.split_params:
                result['splitParams'].append(k.to_map() if k else None)
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.split_params = []
        if m.get('splitParams') is not None:
            for k in m.get('splitParams'):
                temp_model = SubmitCustomerSplitDataRequestSplitParams()
                self.split_params.append(temp_model.from_map(k))
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class SubmitCustomerSplitDataShrinkRequest(TeaModel):
    def __init__(
        self,
        split_params_shrink: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.split_params_shrink = split_params_shrink
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.split_params_shrink is not None:
            result['splitParams'] = self.split_params_shrink
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('splitParams') is not None:
            self.split_params_shrink = m.get('splitParams')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class SubmitCustomerSplitDataResponseBodyResult(TeaModel):
    def __init__(
        self,
        request_id: str = None,
    ):
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.request_id is not None:
            result['requestId'] = self.request_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')
        return self


class SubmitCustomerSplitDataResponseBody(TeaModel):
    def __init__(
        self,
        error_msg: str = None,
        result: SubmitCustomerSplitDataResponseBodyResult = None,
        success: bool = None,
    ):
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
        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg
        if self.result is not None:
            result['result'] = self.result.to_map()
        if self.success is not None:
            result['success'] = self.success
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')
        if m.get('result') is not None:
            temp_model = SubmitCustomerSplitDataResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class SubmitCustomerSplitDataResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: SubmitCustomerSplitDataResponseBody = None,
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
            temp_model = SubmitCustomerSplitDataResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class SubmitKanjianRecordHeaders(TeaModel):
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


class SubmitKanjianRecordRequest(TeaModel):
    def __init__(
        self,
        biz_id: str = None,
        main_task_id: str = None,
        operator_user_id: str = None,
        start_time: int = None,
        title: str = None,
        video_url: str = None,
    ):
        # This parameter is required.
        self.biz_id = biz_id
        # This parameter is required.
        self.main_task_id = main_task_id
        # This parameter is required.
        self.operator_user_id = operator_user_id
        self.start_time = start_time
        self.title = title
        # This parameter is required.
        self.video_url = video_url

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_id is not None:
            result['bizId'] = self.biz_id
        if self.main_task_id is not None:
            result['mainTaskId'] = self.main_task_id
        if self.operator_user_id is not None:
            result['operatorUserId'] = self.operator_user_id
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.title is not None:
            result['title'] = self.title
        if self.video_url is not None:
            result['videoUrl'] = self.video_url
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizId') is not None:
            self.biz_id = m.get('bizId')
        if m.get('mainTaskId') is not None:
            self.main_task_id = m.get('mainTaskId')
        if m.get('operatorUserId') is not None:
            self.operator_user_id = m.get('operatorUserId')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('title') is not None:
            self.title = m.get('title')
        if m.get('videoUrl') is not None:
            self.video_url = m.get('videoUrl')
        return self


class SubmitKanjianRecordResponseBodyResult(TeaModel):
    def __init__(
        self,
        biz_id: str = None,
        execution_id: str = None,
        reason: str = None,
        record_id: str = None,
        status: str = None,
        version_no: str = None,
    ):
        self.biz_id = biz_id
        self.execution_id = execution_id
        self.reason = reason
        self.record_id = record_id
        self.status = status
        self.version_no = version_no

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.biz_id is not None:
            result['bizId'] = self.biz_id
        if self.execution_id is not None:
            result['executionId'] = self.execution_id
        if self.reason is not None:
            result['reason'] = self.reason
        if self.record_id is not None:
            result['recordId'] = self.record_id
        if self.status is not None:
            result['status'] = self.status
        if self.version_no is not None:
            result['versionNo'] = self.version_no
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizId') is not None:
            self.biz_id = m.get('bizId')
        if m.get('executionId') is not None:
            self.execution_id = m.get('executionId')
        if m.get('reason') is not None:
            self.reason = m.get('reason')
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        if m.get('status') is not None:
            self.status = m.get('status')
        if m.get('versionNo') is not None:
            self.version_no = m.get('versionNo')
        return self


class SubmitKanjianRecordResponseBody(TeaModel):
    def __init__(
        self,
        result: SubmitKanjianRecordResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = SubmitKanjianRecordResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class SubmitKanjianRecordResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: SubmitKanjianRecordResponseBody = None,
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
            temp_model = SubmitKanjianRecordResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UpdateDeviceBindingHeaders(TeaModel):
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


class UpdateDeviceBindingRequest(TeaModel):
    def __init__(
        self,
        action: str = None,
        sn: str = None,
        team_code: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.action = action
        # This parameter is required.
        self.sn = sn
        # This parameter is required.
        self.team_code = team_code
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.action is not None:
            result['action'] = self.action
        if self.sn is not None:
            result['sn'] = self.sn
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('sn') is not None:
            self.sn = m.get('sn')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class UpdateDeviceBindingResponseBody(TeaModel):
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


class UpdateDeviceBindingResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UpdateDeviceBindingResponseBody = None,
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
            temp_model = UpdateDeviceBindingResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UpdateKanjianTaskHeaders(TeaModel):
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


class UpdateKanjianTaskRequestReportFieldsOptions(TeaModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
    ):
        self.description = description
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.description is not None:
            result['description'] = self.description
        if self.name is not None:
            result['name'] = self.name
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('name') is not None:
            self.name = m.get('name')
        return self


class UpdateKanjianTaskRequestReportFields(TeaModel):
    def __init__(
        self,
        id: str = None,
        label: str = None,
        list_visible: bool = None,
        options: List[UpdateKanjianTaskRequestReportFieldsOptions] = None,
        requirement: str = None,
        type: str = None,
    ):
        self.id = id
        self.label = label
        self.list_visible = list_visible
        self.options = options
        self.requirement = requirement
        self.type = type

    def validate(self):
        if self.options:
            for k in self.options:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.id is not None:
            result['id'] = self.id
        if self.label is not None:
            result['label'] = self.label
        if self.list_visible is not None:
            result['listVisible'] = self.list_visible
        result['options'] = []
        if self.options is not None:
            for k in self.options:
                result['options'].append(k.to_map() if k else None)
        if self.requirement is not None:
            result['requirement'] = self.requirement
        if self.type is not None:
            result['type'] = self.type
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')
        if m.get('label') is not None:
            self.label = m.get('label')
        if m.get('listVisible') is not None:
            self.list_visible = m.get('listVisible')
        self.options = []
        if m.get('options') is not None:
            for k in m.get('options'):
                temp_model = UpdateKanjianTaskRequestReportFieldsOptions()
                self.options.append(temp_model.from_map(k))
        if m.get('requirement') is not None:
            self.requirement = m.get('requirement')
        if m.get('type') is not None:
            self.type = m.get('type')
        return self


class UpdateKanjianTaskRequestSubTasks(TeaModel):
    def __init__(
        self,
        instruction: str = None,
        name: str = None,
        task_id: str = None,
    ):
        self.instruction = instruction
        self.name = name
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.instruction is not None:
            result['instruction'] = self.instruction
        if self.name is not None:
            result['name'] = self.name
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instruction') is not None:
            self.instruction = m.get('instruction')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class UpdateKanjianTaskRequest(TeaModel):
    def __init__(
        self,
        admin_user_ids: List[str] = None,
        description: str = None,
        executor_user_ids: List[str] = None,
        name: str = None,
        operator_user_id: str = None,
        report_content: str = None,
        report_fields: List[UpdateKanjianTaskRequestReportFields] = None,
        sub_tasks: List[UpdateKanjianTaskRequestSubTasks] = None,
        task_id: str = None,
    ):
        self.admin_user_ids = admin_user_ids
        self.description = description
        self.executor_user_ids = executor_user_ids
        self.name = name
        self.operator_user_id = operator_user_id
        self.report_content = report_content
        self.report_fields = report_fields
        self.sub_tasks = sub_tasks
        self.task_id = task_id

    def validate(self):
        if self.report_fields:
            for k in self.report_fields:
                if k:
                    k.validate()
        if self.sub_tasks:
            for k in self.sub_tasks:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.admin_user_ids is not None:
            result['adminUserIds'] = self.admin_user_ids
        if self.description is not None:
            result['description'] = self.description
        if self.executor_user_ids is not None:
            result['executorUserIds'] = self.executor_user_ids
        if self.name is not None:
            result['name'] = self.name
        if self.operator_user_id is not None:
            result['operatorUserId'] = self.operator_user_id
        if self.report_content is not None:
            result['reportContent'] = self.report_content
        result['reportFields'] = []
        if self.report_fields is not None:
            for k in self.report_fields:
                result['reportFields'].append(k.to_map() if k else None)
        result['subTasks'] = []
        if self.sub_tasks is not None:
            for k in self.sub_tasks:
                result['subTasks'].append(k.to_map() if k else None)
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('adminUserIds') is not None:
            self.admin_user_ids = m.get('adminUserIds')
        if m.get('description') is not None:
            self.description = m.get('description')
        if m.get('executorUserIds') is not None:
            self.executor_user_ids = m.get('executorUserIds')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('operatorUserId') is not None:
            self.operator_user_id = m.get('operatorUserId')
        if m.get('reportContent') is not None:
            self.report_content = m.get('reportContent')
        self.report_fields = []
        if m.get('reportFields') is not None:
            for k in m.get('reportFields'):
                temp_model = UpdateKanjianTaskRequestReportFields()
                self.report_fields.append(temp_model.from_map(k))
        self.sub_tasks = []
        if m.get('subTasks') is not None:
            for k in m.get('subTasks'):
                temp_model = UpdateKanjianTaskRequestSubTasks()
                self.sub_tasks.append(temp_model.from_map(k))
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class UpdateKanjianTaskResponseBodyResult(TeaModel):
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


class UpdateKanjianTaskResponseBody(TeaModel):
    def __init__(
        self,
        result: UpdateKanjianTaskResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = UpdateKanjianTaskResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class UpdateKanjianTaskResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UpdateKanjianTaskResponseBody = None,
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
            temp_model = UpdateKanjianTaskResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UpdateRecordingScheduleHeaders(TeaModel):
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


class UpdateRecordingScheduleRequest(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        start_time: int = None,
        task_id: str = None,
    ):
        self.end_time = end_time
        self.start_time = start_time
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.task_id is not None:
            result['taskId'] = self.task_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')
        return self


class UpdateRecordingScheduleResponseBody(TeaModel):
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


class UpdateRecordingScheduleResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UpdateRecordingScheduleResponseBody = None,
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
            temp_model = UpdateRecordingScheduleResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UpdateServiceRecordHeaders(TeaModel):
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


class UpdateServiceRecordRequest(TeaModel):
    def __init__(
        self,
        record_id: str = None,
        scene_code: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.record_id = record_id
        self.scene_code = scene_code
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_id is not None:
            result['recordId'] = self.record_id
        if self.scene_code is not None:
            result['sceneCode'] = self.scene_code
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        if m.get('sceneCode') is not None:
            self.scene_code = m.get('sceneCode')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class UpdateServiceRecordResponseBodyResult(TeaModel):
    def __init__(
        self,
        record_id: str = None,
    ):
        self.record_id = record_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_id is not None:
            result['recordId'] = self.record_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordId') is not None:
            self.record_id = m.get('recordId')
        return self


class UpdateServiceRecordResponseBody(TeaModel):
    def __init__(
        self,
        result: UpdateServiceRecordResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = UpdateServiceRecordResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class UpdateServiceRecordResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UpdateServiceRecordResponseBody = None,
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
            temp_model = UpdateServiceRecordResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UpdateServiceRecordRestrictHeaders(TeaModel):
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


class UpdateServiceRecordRestrictRequest(TeaModel):
    def __init__(
        self,
        action: str = None,
        record_ids: List[str] = None,
    ):
        # This parameter is required.
        self.action = action
        # This parameter is required.
        self.record_ids = record_ids

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.action is not None:
            result['action'] = self.action
        if self.record_ids is not None:
            result['recordIds'] = self.record_ids
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('recordIds') is not None:
            self.record_ids = m.get('recordIds')
        return self


class UpdateServiceRecordRestrictShrinkRequest(TeaModel):
    def __init__(
        self,
        action: str = None,
        record_ids_shrink: str = None,
    ):
        # This parameter is required.
        self.action = action
        # This parameter is required.
        self.record_ids_shrink = record_ids_shrink

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.action is not None:
            result['action'] = self.action
        if self.record_ids_shrink is not None:
            result['recordIds'] = self.record_ids_shrink
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('action') is not None:
            self.action = m.get('action')
        if m.get('recordIds') is not None:
            self.record_ids_shrink = m.get('recordIds')
        return self


class UpdateServiceRecordRestrictResponseBodyResult(TeaModel):
    def __init__(
        self,
        fail_count: int = None,
        failed_record_ids: List[str] = None,
        success_count: int = None,
        total: int = None,
    ):
        self.fail_count = fail_count
        self.failed_record_ids = failed_record_ids
        self.success_count = success_count
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.fail_count is not None:
            result['failCount'] = self.fail_count
        if self.failed_record_ids is not None:
            result['failedRecordIds'] = self.failed_record_ids
        if self.success_count is not None:
            result['successCount'] = self.success_count
        if self.total is not None:
            result['total'] = self.total
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('failCount') is not None:
            self.fail_count = m.get('failCount')
        if m.get('failedRecordIds') is not None:
            self.failed_record_ids = m.get('failedRecordIds')
        if m.get('successCount') is not None:
            self.success_count = m.get('successCount')
        if m.get('total') is not None:
            self.total = m.get('total')
        return self


class UpdateServiceRecordRestrictResponseBody(TeaModel):
    def __init__(
        self,
        result: UpdateServiceRecordRestrictResponseBodyResult = None,
    ):
        self.result = result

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
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('result') is not None:
            temp_model = UpdateServiceRecordRestrictResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        return self


class UpdateServiceRecordRestrictResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UpdateServiceRecordRestrictResponseBody = None,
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
            temp_model = UpdateServiceRecordRestrictResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class UpdateTeamHeaders(TeaModel):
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


class UpdateTeamRequest(TeaModel):
    def __init__(
        self,
        dialect_code: str = None,
        name: str = None,
        parent_team_code: str = None,
        scene_codes: List[str] = None,
        team_code: str = None,
    ):
        self.dialect_code = dialect_code
        self.name = name
        self.parent_team_code = parent_team_code
        self.scene_codes = scene_codes
        # This parameter is required.
        self.team_code = team_code

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.dialect_code is not None:
            result['dialectCode'] = self.dialect_code
        if self.name is not None:
            result['name'] = self.name
        if self.parent_team_code is not None:
            result['parentTeamCode'] = self.parent_team_code
        if self.scene_codes is not None:
            result['sceneCodes'] = self.scene_codes
        if self.team_code is not None:
            result['teamCode'] = self.team_code
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dialectCode') is not None:
            self.dialect_code = m.get('dialectCode')
        if m.get('name') is not None:
            self.name = m.get('name')
        if m.get('parentTeamCode') is not None:
            self.parent_team_code = m.get('parentTeamCode')
        if m.get('sceneCodes') is not None:
            self.scene_codes = m.get('sceneCodes')
        if m.get('teamCode') is not None:
            self.team_code = m.get('teamCode')
        return self


class UpdateTeamResponseBody(TeaModel):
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


class UpdateTeamResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: UpdateTeamResponseBody = None,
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
            temp_model = UpdateTeamResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


class VideoCustomerSplitHeaders(TeaModel):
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


class VideoCustomerSplitRequestCustomerCustomersAppearance(TeaModel):
    def __init__(
        self,
        end_time: int = None,
        start_time: int = None,
        video_id: str = None,
    ):
        # This parameter is required.
        self.end_time = end_time
        # This parameter is required.
        self.start_time = start_time
        self.video_id = video_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.end_time is not None:
            result['endTime'] = self.end_time
        if self.start_time is not None:
            result['startTime'] = self.start_time
        if self.video_id is not None:
            result['videoId'] = self.video_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')
        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')
        if m.get('videoId') is not None:
            self.video_id = m.get('videoId')
        return self


class VideoCustomerSplitRequestCustomerCustomers(TeaModel):
    def __init__(
        self,
        appearance: VideoCustomerSplitRequestCustomerCustomersAppearance = None,
        customer_id: str = None,
    ):
        # This parameter is required.
        self.appearance = appearance
        # This parameter is required.
        self.customer_id = customer_id

    def validate(self):
        if self.appearance:
            self.appearance.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.appearance is not None:
            result['appearance'] = self.appearance.to_map()
        if self.customer_id is not None:
            result['customerId'] = self.customer_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appearance') is not None:
            temp_model = VideoCustomerSplitRequestCustomerCustomersAppearance()
            self.appearance = temp_model.from_map(m['appearance'])
        if m.get('customerId') is not None:
            self.customer_id = m.get('customerId')
        return self


class VideoCustomerSplitRequestCustomer(TeaModel):
    def __init__(
        self,
        customers: List[VideoCustomerSplitRequestCustomerCustomers] = None,
    ):
        # This parameter is required.
        self.customers = customers

    def validate(self):
        if self.customers:
            for k in self.customers:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['customers'] = []
        if self.customers is not None:
            for k in self.customers:
                result['customers'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.customers = []
        if m.get('customers') is not None:
            for k in m.get('customers'):
                temp_model = VideoCustomerSplitRequestCustomerCustomers()
                self.customers.append(temp_model.from_map(k))
        return self


class VideoCustomerSplitRequest(TeaModel):
    def __init__(
        self,
        customer: VideoCustomerSplitRequestCustomer = None,
        segment_id: str = None,
        user_id: str = None,
    ):
        # This parameter is required.
        self.customer = customer
        # This parameter is required.
        self.segment_id = segment_id
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        if self.customer:
            self.customer.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.customer is not None:
            result['customer'] = self.customer.to_map()
        if self.segment_id is not None:
            result['segmentId'] = self.segment_id
        if self.user_id is not None:
            result['userId'] = self.user_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('customer') is not None:
            temp_model = VideoCustomerSplitRequestCustomer()
            self.customer = temp_model.from_map(m['customer'])
        if m.get('segmentId') is not None:
            self.segment_id = m.get('segmentId')
        if m.get('userId') is not None:
            self.user_id = m.get('userId')
        return self


class VideoCustomerSplitResponseBodyResultCreateServiceRecordResult(TeaModel):
    def __init__(
        self,
        record_ids: List[str] = None,
        segment_id: str = None,
    ):
        self.record_ids = record_ids
        self.segment_id = segment_id

    def validate(self):
        pass

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        if self.record_ids is not None:
            result['recordIds'] = self.record_ids
        if self.segment_id is not None:
            result['segmentId'] = self.segment_id
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('recordIds') is not None:
            self.record_ids = m.get('recordIds')
        if m.get('segmentId') is not None:
            self.segment_id = m.get('segmentId')
        return self


class VideoCustomerSplitResponseBodyResult(TeaModel):
    def __init__(
        self,
        create_service_record_result: List[VideoCustomerSplitResponseBodyResultCreateServiceRecordResult] = None,
    ):
        self.create_service_record_result = create_service_record_result

    def validate(self):
        if self.create_service_record_result:
            for k in self.create_service_record_result:
                if k:
                    k.validate()

    def to_map(self):
        _map = super().to_map()
        if _map is not None:
            return _map

        result = dict()
        result['createServiceRecordResult'] = []
        if self.create_service_record_result is not None:
            for k in self.create_service_record_result:
                result['createServiceRecordResult'].append(k.to_map() if k else None)
        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.create_service_record_result = []
        if m.get('createServiceRecordResult') is not None:
            for k in m.get('createServiceRecordResult'):
                temp_model = VideoCustomerSplitResponseBodyResultCreateServiceRecordResult()
                self.create_service_record_result.append(temp_model.from_map(k))
        return self


class VideoCustomerSplitResponseBody(TeaModel):
    def __init__(
        self,
        error_code: str = None,
        error_msg: str = None,
        result: VideoCustomerSplitResponseBodyResult = None,
        success: str = None,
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
            temp_model = VideoCustomerSplitResponseBodyResult()
            self.result = temp_model.from_map(m['result'])
        if m.get('success') is not None:
            self.success = m.get('success')
        return self


class VideoCustomerSplitResponse(TeaModel):
    def __init__(
        self,
        headers: Dict[str, str] = None,
        status_code: int = None,
        body: VideoCustomerSplitResponseBody = None,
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
            temp_model = VideoCustomerSplitResponseBody()
            self.body = temp_model.from_map(m['body'])
        return self


