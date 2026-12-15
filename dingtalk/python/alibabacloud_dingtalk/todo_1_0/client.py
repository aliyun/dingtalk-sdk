# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from Tea.core import TeaCore

from alibabacloud_tea_openapi.client import Client as OpenApiClient
from alibabacloud_tea_openapi import models as open_api_models
from alibabacloud_gateway_dingtalk.client import Client as GatewayClientClient
from alibabacloud_tea_util.client import Client as UtilClient
from alibabacloud_dingtalk.todo_1_0 import models as dingtalktodo__1__0_models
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

    def count_todo_tasks_with_options(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CountTodoTasksRequest,
        headers: dingtalktodo__1__0_models.CountTodoTasksHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.CountTodoTasksResponse:
        """
        @summary 查询用户待办计数
        
        @param request: CountTodoTasksRequest
        @param headers: CountTodoTasksHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CountTodoTasksResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.from_due_time):
            body['fromDueTime'] = request.from_due_time
        if not UtilClient.is_unset(request.is_done):
            body['isDone'] = request.is_done
        if not UtilClient.is_unset(request.is_recycled):
            body['isRecycled'] = request.is_recycled
        if not UtilClient.is_unset(request.role_types):
            body['roleTypes'] = request.role_types
        if not UtilClient.is_unset(request.to_due_time):
            body['toDueTime'] = request.to_due_time
        if not UtilClient.is_unset(request.todo_type):
            body['todoType'] = request.todo_type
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
            action='CountTodoTasks',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/count',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.CountTodoTasksResponse(),
            self.execute(params, req, runtime)
        )

    async def count_todo_tasks_with_options_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CountTodoTasksRequest,
        headers: dingtalktodo__1__0_models.CountTodoTasksHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.CountTodoTasksResponse:
        """
        @summary 查询用户待办计数
        
        @param request: CountTodoTasksRequest
        @param headers: CountTodoTasksHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CountTodoTasksResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.from_due_time):
            body['fromDueTime'] = request.from_due_time
        if not UtilClient.is_unset(request.is_done):
            body['isDone'] = request.is_done
        if not UtilClient.is_unset(request.is_recycled):
            body['isRecycled'] = request.is_recycled
        if not UtilClient.is_unset(request.role_types):
            body['roleTypes'] = request.role_types
        if not UtilClient.is_unset(request.to_due_time):
            body['toDueTime'] = request.to_due_time
        if not UtilClient.is_unset(request.todo_type):
            body['todoType'] = request.todo_type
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
            action='CountTodoTasks',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/count',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.CountTodoTasksResponse(),
            await self.execute_async(params, req, runtime)
        )

    def count_todo_tasks(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CountTodoTasksRequest,
    ) -> dingtalktodo__1__0_models.CountTodoTasksResponse:
        """
        @summary 查询用户待办计数
        
        @param request: CountTodoTasksRequest
        @return: CountTodoTasksResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.CountTodoTasksHeaders()
        return self.count_todo_tasks_with_options(union_id, request, headers, runtime)

    async def count_todo_tasks_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CountTodoTasksRequest,
    ) -> dingtalktodo__1__0_models.CountTodoTasksResponse:
        """
        @summary 查询用户待办计数
        
        @param request: CountTodoTasksRequest
        @return: CountTodoTasksResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.CountTodoTasksHeaders()
        return await self.count_todo_tasks_with_options_async(union_id, request, headers, runtime)

    def create_personal_todo_task_with_options(
        self,
        request: dingtalktodo__1__0_models.CreatePersonalTodoTaskRequest,
        headers: dingtalktodo__1__0_models.CreatePersonalTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.CreatePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份创建个人待办
        
        @param request: CreatePersonalTodoTaskRequest
        @param headers: CreatePersonalTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreatePersonalTodoTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.due_time):
            body['dueTime'] = request.due_time
        if not UtilClient.is_unset(request.executor_ids):
            body['executorIds'] = request.executor_ids
        if not UtilClient.is_unset(request.notify_configs):
            body['notifyConfigs'] = request.notify_configs
        if not UtilClient.is_unset(request.participant_ids):
            body['participantIds'] = request.participant_ids
        if not UtilClient.is_unset(request.reminder_time_stamp):
            body['reminderTimeStamp'] = request.reminder_time_stamp
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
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
            action='CreatePersonalTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/me/personalTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.CreatePersonalTodoTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_personal_todo_task_with_options_async(
        self,
        request: dingtalktodo__1__0_models.CreatePersonalTodoTaskRequest,
        headers: dingtalktodo__1__0_models.CreatePersonalTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.CreatePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份创建个人待办
        
        @param request: CreatePersonalTodoTaskRequest
        @param headers: CreatePersonalTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreatePersonalTodoTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.due_time):
            body['dueTime'] = request.due_time
        if not UtilClient.is_unset(request.executor_ids):
            body['executorIds'] = request.executor_ids
        if not UtilClient.is_unset(request.notify_configs):
            body['notifyConfigs'] = request.notify_configs
        if not UtilClient.is_unset(request.participant_ids):
            body['participantIds'] = request.participant_ids
        if not UtilClient.is_unset(request.reminder_time_stamp):
            body['reminderTimeStamp'] = request.reminder_time_stamp
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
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
            action='CreatePersonalTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/me/personalTasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.CreatePersonalTodoTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_personal_todo_task(
        self,
        request: dingtalktodo__1__0_models.CreatePersonalTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.CreatePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份创建个人待办
        
        @param request: CreatePersonalTodoTaskRequest
        @return: CreatePersonalTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.CreatePersonalTodoTaskHeaders()
        return self.create_personal_todo_task_with_options(request, headers, runtime)

    async def create_personal_todo_task_async(
        self,
        request: dingtalktodo__1__0_models.CreatePersonalTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.CreatePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份创建个人待办
        
        @param request: CreatePersonalTodoTaskRequest
        @return: CreatePersonalTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.CreatePersonalTodoTaskHeaders()
        return await self.create_personal_todo_task_with_options_async(request, headers, runtime)

    def create_todo_task_with_options(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CreateTodoTaskRequest,
        headers: dingtalktodo__1__0_models.CreateTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.CreateTodoTaskResponse:
        """
        @summary 创建待办
        
        @param request: CreateTodoTaskRequest
        @param headers: CreateTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTodoTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.action_list):
            body['actionList'] = request.action_list
        if not UtilClient.is_unset(request.biz_category_id):
            body['bizCategoryId'] = request.biz_category_id
        if not UtilClient.is_unset(request.content_field_list):
            body['contentFieldList'] = request.content_field_list
        if not UtilClient.is_unset(request.creator_id):
            body['creatorId'] = request.creator_id
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.detail_url):
            body['detailUrl'] = request.detail_url
        if not UtilClient.is_unset(request.due_time):
            body['dueTime'] = request.due_time
        if not UtilClient.is_unset(request.executor_ids):
            body['executorIds'] = request.executor_ids
        if not UtilClient.is_unset(request.is_only_show_executor):
            body['isOnlyShowExecutor'] = request.is_only_show_executor
        if not UtilClient.is_unset(request.notify_configs):
            body['notifyConfigs'] = request.notify_configs
        if not UtilClient.is_unset(request.participant_ids):
            body['participantIds'] = request.participant_ids
        if not UtilClient.is_unset(request.priority):
            body['priority'] = request.priority
        if not UtilClient.is_unset(request.remind_notify_configs):
            body['remindNotifyConfigs'] = request.remind_notify_configs
        if not UtilClient.is_unset(request.reminder_time_stamp):
            body['reminderTimeStamp'] = request.reminder_time_stamp
        if not UtilClient.is_unset(request.source_id):
            body['sourceId'] = request.source_id
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
        if not UtilClient.is_unset(request.third_extension):
            body['thirdExtension'] = request.third_extension
        if not UtilClient.is_unset(request.todo_type):
            body['todoType'] = request.todo_type
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.CreateTodoTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def create_todo_task_with_options_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CreateTodoTaskRequest,
        headers: dingtalktodo__1__0_models.CreateTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.CreateTodoTaskResponse:
        """
        @summary 创建待办
        
        @param request: CreateTodoTaskRequest
        @param headers: CreateTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTodoTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.action_list):
            body['actionList'] = request.action_list
        if not UtilClient.is_unset(request.biz_category_id):
            body['bizCategoryId'] = request.biz_category_id
        if not UtilClient.is_unset(request.content_field_list):
            body['contentFieldList'] = request.content_field_list
        if not UtilClient.is_unset(request.creator_id):
            body['creatorId'] = request.creator_id
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.detail_url):
            body['detailUrl'] = request.detail_url
        if not UtilClient.is_unset(request.due_time):
            body['dueTime'] = request.due_time
        if not UtilClient.is_unset(request.executor_ids):
            body['executorIds'] = request.executor_ids
        if not UtilClient.is_unset(request.is_only_show_executor):
            body['isOnlyShowExecutor'] = request.is_only_show_executor
        if not UtilClient.is_unset(request.notify_configs):
            body['notifyConfigs'] = request.notify_configs
        if not UtilClient.is_unset(request.participant_ids):
            body['participantIds'] = request.participant_ids
        if not UtilClient.is_unset(request.priority):
            body['priority'] = request.priority
        if not UtilClient.is_unset(request.remind_notify_configs):
            body['remindNotifyConfigs'] = request.remind_notify_configs
        if not UtilClient.is_unset(request.reminder_time_stamp):
            body['reminderTimeStamp'] = request.reminder_time_stamp
        if not UtilClient.is_unset(request.source_id):
            body['sourceId'] = request.source_id
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
        if not UtilClient.is_unset(request.third_extension):
            body['thirdExtension'] = request.third_extension
        if not UtilClient.is_unset(request.todo_type):
            body['todoType'] = request.todo_type
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.CreateTodoTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_todo_task(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CreateTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.CreateTodoTaskResponse:
        """
        @summary 创建待办
        
        @param request: CreateTodoTaskRequest
        @return: CreateTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.CreateTodoTaskHeaders()
        return self.create_todo_task_with_options(union_id, request, headers, runtime)

    async def create_todo_task_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CreateTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.CreateTodoTaskResponse:
        """
        @summary 创建待办
        
        @param request: CreateTodoTaskRequest
        @return: CreateTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.CreateTodoTaskHeaders()
        return await self.create_todo_task_with_options_async(union_id, request, headers, runtime)

    def create_todo_type_config_with_options(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CreateTodoTypeConfigRequest,
        headers: dingtalktodo__1__0_models.CreateTodoTypeConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.CreateTodoTypeConfigResponse:
        """
        @summary 创建待办卡片类型配置
        
        @param request: CreateTodoTypeConfigRequest
        @param headers: CreateTodoTypeConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTodoTypeConfigResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.action_list):
            body['actionList'] = request.action_list
        if not UtilClient.is_unset(request.card_type):
            body['cardType'] = request.card_type
        if not UtilClient.is_unset(request.content_field_list):
            body['contentFieldList'] = request.content_field_list
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.icon):
            body['icon'] = request.icon
        if not UtilClient.is_unset(request.pc_detail_url_open_mode):
            body['pcDetailUrlOpenMode'] = request.pc_detail_url_open_mode
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateTodoTypeConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/configs/types',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.CreateTodoTypeConfigResponse(),
            self.execute(params, req, runtime)
        )

    async def create_todo_type_config_with_options_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CreateTodoTypeConfigRequest,
        headers: dingtalktodo__1__0_models.CreateTodoTypeConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.CreateTodoTypeConfigResponse:
        """
        @summary 创建待办卡片类型配置
        
        @param request: CreateTodoTypeConfigRequest
        @param headers: CreateTodoTypeConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: CreateTodoTypeConfigResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.action_list):
            body['actionList'] = request.action_list
        if not UtilClient.is_unset(request.card_type):
            body['cardType'] = request.card_type
        if not UtilClient.is_unset(request.content_field_list):
            body['contentFieldList'] = request.content_field_list
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.icon):
            body['icon'] = request.icon
        if not UtilClient.is_unset(request.pc_detail_url_open_mode):
            body['pcDetailUrlOpenMode'] = request.pc_detail_url_open_mode
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='CreateTodoTypeConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/configs/types',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.CreateTodoTypeConfigResponse(),
            await self.execute_async(params, req, runtime)
        )

    def create_todo_type_config(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CreateTodoTypeConfigRequest,
    ) -> dingtalktodo__1__0_models.CreateTodoTypeConfigResponse:
        """
        @summary 创建待办卡片类型配置
        
        @param request: CreateTodoTypeConfigRequest
        @return: CreateTodoTypeConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.CreateTodoTypeConfigHeaders()
        return self.create_todo_type_config_with_options(union_id, request, headers, runtime)

    async def create_todo_type_config_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.CreateTodoTypeConfigRequest,
    ) -> dingtalktodo__1__0_models.CreateTodoTypeConfigResponse:
        """
        @summary 创建待办卡片类型配置
        
        @param request: CreateTodoTypeConfigRequest
        @return: CreateTodoTypeConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.CreateTodoTypeConfigHeaders()
        return await self.create_todo_type_config_with_options_async(union_id, request, headers, runtime)

    def delete_personal_todo_task_with_options(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.DeletePersonalTodoTaskRequest,
        headers: dingtalktodo__1__0_models.DeletePersonalTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.DeletePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份删除待办
        
        @param request: DeletePersonalTodoTaskRequest
        @param headers: DeletePersonalTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeletePersonalTodoTaskResponse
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
            action='DeletePersonalTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/me/tasks/{task_id}/remove',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.DeletePersonalTodoTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def delete_personal_todo_task_with_options_async(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.DeletePersonalTodoTaskRequest,
        headers: dingtalktodo__1__0_models.DeletePersonalTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.DeletePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份删除待办
        
        @param request: DeletePersonalTodoTaskRequest
        @param headers: DeletePersonalTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeletePersonalTodoTaskResponse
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
            action='DeletePersonalTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/me/tasks/{task_id}/remove',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.DeletePersonalTodoTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def delete_personal_todo_task(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.DeletePersonalTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.DeletePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份删除待办
        
        @param request: DeletePersonalTodoTaskRequest
        @return: DeletePersonalTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.DeletePersonalTodoTaskHeaders()
        return self.delete_personal_todo_task_with_options(task_id, request, headers, runtime)

    async def delete_personal_todo_task_async(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.DeletePersonalTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.DeletePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份删除待办
        
        @param request: DeletePersonalTodoTaskRequest
        @return: DeletePersonalTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.DeletePersonalTodoTaskHeaders()
        return await self.delete_personal_todo_task_with_options_async(task_id, request, headers, runtime)

    def delete_todo_task_with_options(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.DeleteTodoTaskRequest,
        headers: dingtalktodo__1__0_models.DeleteTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.DeleteTodoTaskResponse:
        """
        @summary 删除待办
        
        @param request: DeleteTodoTaskRequest
        @param headers: DeleteTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteTodoTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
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
            action='DeleteTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.DeleteTodoTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def delete_todo_task_with_options_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.DeleteTodoTaskRequest,
        headers: dingtalktodo__1__0_models.DeleteTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.DeleteTodoTaskResponse:
        """
        @summary 删除待办
        
        @param request: DeleteTodoTaskRequest
        @param headers: DeleteTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: DeleteTodoTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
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
            action='DeleteTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.DeleteTodoTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def delete_todo_task(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.DeleteTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.DeleteTodoTaskResponse:
        """
        @summary 删除待办
        
        @param request: DeleteTodoTaskRequest
        @return: DeleteTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.DeleteTodoTaskHeaders()
        return self.delete_todo_task_with_options(union_id, task_id, request, headers, runtime)

    async def delete_todo_task_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.DeleteTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.DeleteTodoTaskResponse:
        """
        @summary 删除待办
        
        @param request: DeleteTodoTaskRequest
        @return: DeleteTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.DeleteTodoTaskHeaders()
        return await self.delete_todo_task_with_options_async(union_id, task_id, request, headers, runtime)

    def get_todo_task_with_options(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskRequest,
        headers: dingtalktodo__1__0_models.GetTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.GetTodoTaskResponse:
        """
        @summary 查询待办
        
        @param request: GetTodoTaskRequest
        @param headers: GetTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTodoTaskResponse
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
            action='GetTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.GetTodoTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def get_todo_task_with_options_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskRequest,
        headers: dingtalktodo__1__0_models.GetTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.GetTodoTaskResponse:
        """
        @summary 查询待办
        
        @param request: GetTodoTaskRequest
        @param headers: GetTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTodoTaskResponse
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
            action='GetTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.GetTodoTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_todo_task(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.GetTodoTaskResponse:
        """
        @summary 查询待办
        
        @param request: GetTodoTaskRequest
        @return: GetTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.GetTodoTaskHeaders()
        return self.get_todo_task_with_options(union_id, task_id, request, headers, runtime)

    async def get_todo_task_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.GetTodoTaskResponse:
        """
        @summary 查询待办
        
        @param request: GetTodoTaskRequest
        @return: GetTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.GetTodoTaskHeaders()
        return await self.get_todo_task_with_options_async(union_id, task_id, request, headers, runtime)

    def get_todo_task_by_source_id_with_options(
        self,
        union_id: str,
        source_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskBySourceIdRequest,
        headers: dingtalktodo__1__0_models.GetTodoTaskBySourceIdHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.GetTodoTaskBySourceIdResponse:
        """
        @summary 根据sourceId查询待办详情
        
        @param request: GetTodoTaskBySourceIdRequest
        @param headers: GetTodoTaskBySourceIdHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTodoTaskBySourceIdResponse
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
            action='GetTodoTaskBySourceId',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/sources/{source_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.GetTodoTaskBySourceIdResponse(),
            self.execute(params, req, runtime)
        )

    async def get_todo_task_by_source_id_with_options_async(
        self,
        union_id: str,
        source_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskBySourceIdRequest,
        headers: dingtalktodo__1__0_models.GetTodoTaskBySourceIdHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.GetTodoTaskBySourceIdResponse:
        """
        @summary 根据sourceId查询待办详情
        
        @param request: GetTodoTaskBySourceIdRequest
        @param headers: GetTodoTaskBySourceIdHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTodoTaskBySourceIdResponse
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
            action='GetTodoTaskBySourceId',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/sources/{source_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.GetTodoTaskBySourceIdResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_todo_task_by_source_id(
        self,
        union_id: str,
        source_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskBySourceIdRequest,
    ) -> dingtalktodo__1__0_models.GetTodoTaskBySourceIdResponse:
        """
        @summary 根据sourceId查询待办详情
        
        @param request: GetTodoTaskBySourceIdRequest
        @return: GetTodoTaskBySourceIdResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.GetTodoTaskBySourceIdHeaders()
        return self.get_todo_task_by_source_id_with_options(union_id, source_id, request, headers, runtime)

    async def get_todo_task_by_source_id_async(
        self,
        union_id: str,
        source_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskBySourceIdRequest,
    ) -> dingtalktodo__1__0_models.GetTodoTaskBySourceIdResponse:
        """
        @summary 根据sourceId查询待办详情
        
        @param request: GetTodoTaskBySourceIdRequest
        @return: GetTodoTaskBySourceIdResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.GetTodoTaskBySourceIdHeaders()
        return await self.get_todo_task_by_source_id_with_options_async(union_id, source_id, request, headers, runtime)

    def get_todo_task_detail_with_options(
        self,
        task_id: str,
        union_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskDetailRequest,
        headers: dingtalktodo__1__0_models.GetTodoTaskDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.GetTodoTaskDetailResponse:
        """
        @summary 专属钉根据待办ID查询待办详情
        
        @param request: GetTodoTaskDetailRequest
        @param headers: GetTodoTaskDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTodoTaskDetailResponse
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
            action='GetTodoTaskDetail',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/exclusive/users/{union_id}/tasks/{task_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.GetTodoTaskDetailResponse(),
            self.execute(params, req, runtime)
        )

    async def get_todo_task_detail_with_options_async(
        self,
        task_id: str,
        union_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskDetailRequest,
        headers: dingtalktodo__1__0_models.GetTodoTaskDetailHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.GetTodoTaskDetailResponse:
        """
        @summary 专属钉根据待办ID查询待办详情
        
        @param request: GetTodoTaskDetailRequest
        @param headers: GetTodoTaskDetailHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTodoTaskDetailResponse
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
            action='GetTodoTaskDetail',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/exclusive/users/{union_id}/tasks/{task_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.GetTodoTaskDetailResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_todo_task_detail(
        self,
        task_id: str,
        union_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskDetailRequest,
    ) -> dingtalktodo__1__0_models.GetTodoTaskDetailResponse:
        """
        @summary 专属钉根据待办ID查询待办详情
        
        @param request: GetTodoTaskDetailRequest
        @return: GetTodoTaskDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.GetTodoTaskDetailHeaders()
        return self.get_todo_task_detail_with_options(task_id, union_id, request, headers, runtime)

    async def get_todo_task_detail_async(
        self,
        task_id: str,
        union_id: str,
        request: dingtalktodo__1__0_models.GetTodoTaskDetailRequest,
    ) -> dingtalktodo__1__0_models.GetTodoTaskDetailResponse:
        """
        @summary 专属钉根据待办ID查询待办详情
        
        @param request: GetTodoTaskDetailRequest
        @return: GetTodoTaskDetailResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.GetTodoTaskDetailHeaders()
        return await self.get_todo_task_detail_with_options_async(task_id, union_id, request, headers, runtime)

    def get_todo_type_config_with_options(
        self,
        union_id: str,
        card_type_id: str,
        request: dingtalktodo__1__0_models.GetTodoTypeConfigRequest,
        headers: dingtalktodo__1__0_models.GetTodoTypeConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.GetTodoTypeConfigResponse:
        """
        @summary 根据id获取待办卡片类型配置
        
        @param request: GetTodoTypeConfigRequest
        @param headers: GetTodoTypeConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTodoTypeConfigResponse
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
            action='GetTodoTypeConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/configs/types/{card_type_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.GetTodoTypeConfigResponse(),
            self.execute(params, req, runtime)
        )

    async def get_todo_type_config_with_options_async(
        self,
        union_id: str,
        card_type_id: str,
        request: dingtalktodo__1__0_models.GetTodoTypeConfigRequest,
        headers: dingtalktodo__1__0_models.GetTodoTypeConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.GetTodoTypeConfigResponse:
        """
        @summary 根据id获取待办卡片类型配置
        
        @param request: GetTodoTypeConfigRequest
        @param headers: GetTodoTypeConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: GetTodoTypeConfigResponse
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
            action='GetTodoTypeConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/configs/types/{card_type_id}',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.GetTodoTypeConfigResponse(),
            await self.execute_async(params, req, runtime)
        )

    def get_todo_type_config(
        self,
        union_id: str,
        card_type_id: str,
        request: dingtalktodo__1__0_models.GetTodoTypeConfigRequest,
    ) -> dingtalktodo__1__0_models.GetTodoTypeConfigResponse:
        """
        @summary 根据id获取待办卡片类型配置
        
        @param request: GetTodoTypeConfigRequest
        @return: GetTodoTypeConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.GetTodoTypeConfigHeaders()
        return self.get_todo_type_config_with_options(union_id, card_type_id, request, headers, runtime)

    async def get_todo_type_config_async(
        self,
        union_id: str,
        card_type_id: str,
        request: dingtalktodo__1__0_models.GetTodoTypeConfigRequest,
    ) -> dingtalktodo__1__0_models.GetTodoTypeConfigResponse:
        """
        @summary 根据id获取待办卡片类型配置
        
        @param request: GetTodoTypeConfigRequest
        @return: GetTodoTypeConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.GetTodoTypeConfigHeaders()
        return await self.get_todo_type_config_with_options_async(union_id, card_type_id, request, headers, runtime)

    def hide_user_todo_task_with_options(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.HideUserTodoTaskRequest,
        headers: dingtalktodo__1__0_models.HideUserTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.HideUserTodoTaskResponse:
        """
        @summary 根据待办ID删除用户的某条待办任务。该操作仅删除某个用户自己的待办视图，该待办本身依然还存在，其他执行者依然可以看见该待办。
        
        @param request: HideUserTodoTaskRequest
        @param headers: HideUserTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: HideUserTodoTaskResponse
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
            action='HideUserTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}/hide',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.HideUserTodoTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def hide_user_todo_task_with_options_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.HideUserTodoTaskRequest,
        headers: dingtalktodo__1__0_models.HideUserTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.HideUserTodoTaskResponse:
        """
        @summary 根据待办ID删除用户的某条待办任务。该操作仅删除某个用户自己的待办视图，该待办本身依然还存在，其他执行者依然可以看见该待办。
        
        @param request: HideUserTodoTaskRequest
        @param headers: HideUserTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: HideUserTodoTaskResponse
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
            action='HideUserTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}/hide',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.HideUserTodoTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def hide_user_todo_task(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.HideUserTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.HideUserTodoTaskResponse:
        """
        @summary 根据待办ID删除用户的某条待办任务。该操作仅删除某个用户自己的待办视图，该待办本身依然还存在，其他执行者依然可以看见该待办。
        
        @param request: HideUserTodoTaskRequest
        @return: HideUserTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.HideUserTodoTaskHeaders()
        return self.hide_user_todo_task_with_options(union_id, task_id, request, headers, runtime)

    async def hide_user_todo_task_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.HideUserTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.HideUserTodoTaskResponse:
        """
        @summary 根据待办ID删除用户的某条待办任务。该操作仅删除某个用户自己的待办视图，该待办本身依然还存在，其他执行者依然可以看见该待办。
        
        @param request: HideUserTodoTaskRequest
        @return: HideUserTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.HideUserTodoTaskHeaders()
        return await self.hide_user_todo_task_with_options_async(union_id, task_id, request, headers, runtime)

    def list_all_biz_category_with_options(
        self,
        request: dingtalktodo__1__0_models.ListAllBizCategoryRequest,
        headers: dingtalktodo__1__0_models.ListAllBizCategoryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.ListAllBizCategoryResponse:
        """
        @summary 查询待办应用下所有二级分类
        
        @param request: ListAllBizCategoryRequest
        @param headers: ListAllBizCategoryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListAllBizCategoryResponse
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
            action='ListAllBizCategory',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/apps/allBizcategories/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.ListAllBizCategoryResponse(),
            self.execute(params, req, runtime)
        )

    async def list_all_biz_category_with_options_async(
        self,
        request: dingtalktodo__1__0_models.ListAllBizCategoryRequest,
        headers: dingtalktodo__1__0_models.ListAllBizCategoryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.ListAllBizCategoryResponse:
        """
        @summary 查询待办应用下所有二级分类
        
        @param request: ListAllBizCategoryRequest
        @param headers: ListAllBizCategoryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: ListAllBizCategoryResponse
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
            action='ListAllBizCategory',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/apps/allBizcategories/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.ListAllBizCategoryResponse(),
            await self.execute_async(params, req, runtime)
        )

    def list_all_biz_category(
        self,
        request: dingtalktodo__1__0_models.ListAllBizCategoryRequest,
    ) -> dingtalktodo__1__0_models.ListAllBizCategoryResponse:
        """
        @summary 查询待办应用下所有二级分类
        
        @param request: ListAllBizCategoryRequest
        @return: ListAllBizCategoryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.ListAllBizCategoryHeaders()
        return self.list_all_biz_category_with_options(request, headers, runtime)

    async def list_all_biz_category_async(
        self,
        request: dingtalktodo__1__0_models.ListAllBizCategoryRequest,
    ) -> dingtalktodo__1__0_models.ListAllBizCategoryResponse:
        """
        @summary 查询待办应用下所有二级分类
        
        @param request: ListAllBizCategoryRequest
        @return: ListAllBizCategoryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.ListAllBizCategoryHeaders()
        return await self.list_all_biz_category_with_options_async(request, headers, runtime)

    def query_org_config_with_options(
        self,
        request: dingtalktodo__1__0_models.QueryOrgConfigRequest,
        headers: dingtalktodo__1__0_models.QueryOrgConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.QueryOrgConfigResponse:
        """
        @summary 查询企业配置
        
        @param request: QueryOrgConfigRequest
        @param headers: QueryOrgConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryOrgConfigResponse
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
            action='QueryOrgConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/organizations/configs',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.QueryOrgConfigResponse(),
            self.execute(params, req, runtime)
        )

    async def query_org_config_with_options_async(
        self,
        request: dingtalktodo__1__0_models.QueryOrgConfigRequest,
        headers: dingtalktodo__1__0_models.QueryOrgConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.QueryOrgConfigResponse:
        """
        @summary 查询企业配置
        
        @param request: QueryOrgConfigRequest
        @param headers: QueryOrgConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryOrgConfigResponse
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
            action='QueryOrgConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/organizations/configs',
            method='GET',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.QueryOrgConfigResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_org_config(
        self,
        request: dingtalktodo__1__0_models.QueryOrgConfigRequest,
    ) -> dingtalktodo__1__0_models.QueryOrgConfigResponse:
        """
        @summary 查询企业配置
        
        @param request: QueryOrgConfigRequest
        @return: QueryOrgConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.QueryOrgConfigHeaders()
        return self.query_org_config_with_options(request, headers, runtime)

    async def query_org_config_async(
        self,
        request: dingtalktodo__1__0_models.QueryOrgConfigRequest,
    ) -> dingtalktodo__1__0_models.QueryOrgConfigResponse:
        """
        @summary 查询企业配置
        
        @param request: QueryOrgConfigRequest
        @return: QueryOrgConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.QueryOrgConfigHeaders()
        return await self.query_org_config_with_options_async(request, headers, runtime)

    def query_org_todo_by_user_with_options(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryOrgTodoByUserRequest,
        headers: dingtalktodo__1__0_models.QueryOrgTodoByUserHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.QueryOrgTodoByUserResponse:
        """
        @summary 查询用户企业类型待办列表，支持查询当前企业的一方应用、三方应用、自建应用产生的工作待办数据
        
        @param request: QueryOrgTodoByUserRequest
        @param headers: QueryOrgTodoByUserHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryOrgTodoByUserResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.from_due_time):
            body['fromDueTime'] = request.from_due_time
        if not UtilClient.is_unset(request.is_done):
            body['isDone'] = request.is_done
        if not UtilClient.is_unset(request.max_results):
            body['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.modified_time):
            body['modifiedTime'] = request.modified_time
        if not UtilClient.is_unset(request.need_personal_todo):
            body['needPersonalTodo'] = request.need_personal_todo
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.order_by):
            body['orderBy'] = request.order_by
        if not UtilClient.is_unset(request.order_direction):
            body['orderDirection'] = request.order_direction
        if not UtilClient.is_unset(request.role_types):
            body['roleTypes'] = request.role_types
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
        if not UtilClient.is_unset(request.to_due_time):
            body['toDueTime'] = request.to_due_time
        if not UtilClient.is_unset(request.todo_type):
            body['todoType'] = request.todo_type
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
            action='QueryOrgTodoByUser',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/organizations/tasks/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.QueryOrgTodoByUserResponse(),
            self.execute(params, req, runtime)
        )

    async def query_org_todo_by_user_with_options_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryOrgTodoByUserRequest,
        headers: dingtalktodo__1__0_models.QueryOrgTodoByUserHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.QueryOrgTodoByUserResponse:
        """
        @summary 查询用户企业类型待办列表，支持查询当前企业的一方应用、三方应用、自建应用产生的工作待办数据
        
        @param request: QueryOrgTodoByUserRequest
        @param headers: QueryOrgTodoByUserHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryOrgTodoByUserResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.from_due_time):
            body['fromDueTime'] = request.from_due_time
        if not UtilClient.is_unset(request.is_done):
            body['isDone'] = request.is_done
        if not UtilClient.is_unset(request.max_results):
            body['maxResults'] = request.max_results
        if not UtilClient.is_unset(request.modified_time):
            body['modifiedTime'] = request.modified_time
        if not UtilClient.is_unset(request.need_personal_todo):
            body['needPersonalTodo'] = request.need_personal_todo
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.order_by):
            body['orderBy'] = request.order_by
        if not UtilClient.is_unset(request.order_direction):
            body['orderDirection'] = request.order_direction
        if not UtilClient.is_unset(request.role_types):
            body['roleTypes'] = request.role_types
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
        if not UtilClient.is_unset(request.to_due_time):
            body['toDueTime'] = request.to_due_time
        if not UtilClient.is_unset(request.todo_type):
            body['todoType'] = request.todo_type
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
            action='QueryOrgTodoByUser',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/organizations/tasks/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.QueryOrgTodoByUserResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_org_todo_by_user(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryOrgTodoByUserRequest,
    ) -> dingtalktodo__1__0_models.QueryOrgTodoByUserResponse:
        """
        @summary 查询用户企业类型待办列表，支持查询当前企业的一方应用、三方应用、自建应用产生的工作待办数据
        
        @param request: QueryOrgTodoByUserRequest
        @return: QueryOrgTodoByUserResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.QueryOrgTodoByUserHeaders()
        return self.query_org_todo_by_user_with_options(union_id, request, headers, runtime)

    async def query_org_todo_by_user_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryOrgTodoByUserRequest,
    ) -> dingtalktodo__1__0_models.QueryOrgTodoByUserResponse:
        """
        @summary 查询用户企业类型待办列表，支持查询当前企业的一方应用、三方应用、自建应用产生的工作待办数据
        
        @param request: QueryOrgTodoByUserRequest
        @return: QueryOrgTodoByUserResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.QueryOrgTodoByUserHeaders()
        return await self.query_org_todo_by_user_with_options_async(union_id, request, headers, runtime)

    def query_org_todo_tasks_with_options(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryOrgTodoTasksRequest,
        headers: dingtalktodo__1__0_models.QueryOrgTodoTasksHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.QueryOrgTodoTasksResponse:
        """
        @summary 查询企业下用户待办列表
        
        @param request: QueryOrgTodoTasksRequest
        @param headers: QueryOrgTodoTasksHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryOrgTodoTasksResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.is_done):
            body['isDone'] = request.is_done
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.role_types):
            body['roleTypes'] = request.role_types
        if not UtilClient.is_unset(request.todo_type):
            body['todoType'] = request.todo_type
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
            action='QueryOrgTodoTasks',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/org/tasks/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.QueryOrgTodoTasksResponse(),
            self.execute(params, req, runtime)
        )

    async def query_org_todo_tasks_with_options_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryOrgTodoTasksRequest,
        headers: dingtalktodo__1__0_models.QueryOrgTodoTasksHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.QueryOrgTodoTasksResponse:
        """
        @summary 查询企业下用户待办列表
        
        @param request: QueryOrgTodoTasksRequest
        @param headers: QueryOrgTodoTasksHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryOrgTodoTasksResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.is_done):
            body['isDone'] = request.is_done
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.role_types):
            body['roleTypes'] = request.role_types
        if not UtilClient.is_unset(request.todo_type):
            body['todoType'] = request.todo_type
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
            action='QueryOrgTodoTasks',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/org/tasks/query',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.QueryOrgTodoTasksResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_org_todo_tasks(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryOrgTodoTasksRequest,
    ) -> dingtalktodo__1__0_models.QueryOrgTodoTasksResponse:
        """
        @summary 查询企业下用户待办列表
        
        @param request: QueryOrgTodoTasksRequest
        @return: QueryOrgTodoTasksResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.QueryOrgTodoTasksHeaders()
        return self.query_org_todo_tasks_with_options(union_id, request, headers, runtime)

    async def query_org_todo_tasks_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryOrgTodoTasksRequest,
    ) -> dingtalktodo__1__0_models.QueryOrgTodoTasksResponse:
        """
        @summary 查询企业下用户待办列表
        
        @param request: QueryOrgTodoTasksRequest
        @return: QueryOrgTodoTasksResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.QueryOrgTodoTasksHeaders()
        return await self.query_org_todo_tasks_with_options_async(union_id, request, headers, runtime)

    def query_todo_tasks_with_options(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryTodoTasksRequest,
        headers: dingtalktodo__1__0_models.QueryTodoTasksHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.QueryTodoTasksResponse:
        """
        @summary 查询用户待办列表
        
        @param request: QueryTodoTasksRequest
        @param headers: QueryTodoTasksHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryTodoTasksResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.category):
            body['category'] = request.category
        if not UtilClient.is_unset(request.from_due_time):
            body['fromDueTime'] = request.from_due_time
        if not UtilClient.is_unset(request.is_done):
            body['isDone'] = request.is_done
        if not UtilClient.is_unset(request.is_recycled):
            body['isRecycled'] = request.is_recycled
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.order_by):
            body['orderBy'] = request.order_by
        if not UtilClient.is_unset(request.order_direction):
            body['orderDirection'] = request.order_direction
        if not UtilClient.is_unset(request.role_types):
            body['roleTypes'] = request.role_types
        if not UtilClient.is_unset(request.to_due_time):
            body['toDueTime'] = request.to_due_time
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
            action='QueryTodoTasks',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.QueryTodoTasksResponse(),
            self.execute(params, req, runtime)
        )

    async def query_todo_tasks_with_options_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryTodoTasksRequest,
        headers: dingtalktodo__1__0_models.QueryTodoTasksHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.QueryTodoTasksResponse:
        """
        @summary 查询用户待办列表
        
        @param request: QueryTodoTasksRequest
        @param headers: QueryTodoTasksHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: QueryTodoTasksResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.category):
            body['category'] = request.category
        if not UtilClient.is_unset(request.from_due_time):
            body['fromDueTime'] = request.from_due_time
        if not UtilClient.is_unset(request.is_done):
            body['isDone'] = request.is_done
        if not UtilClient.is_unset(request.is_recycled):
            body['isRecycled'] = request.is_recycled
        if not UtilClient.is_unset(request.next_token):
            body['nextToken'] = request.next_token
        if not UtilClient.is_unset(request.order_by):
            body['orderBy'] = request.order_by
        if not UtilClient.is_unset(request.order_direction):
            body['orderDirection'] = request.order_direction
        if not UtilClient.is_unset(request.role_types):
            body['roleTypes'] = request.role_types
        if not UtilClient.is_unset(request.to_due_time):
            body['toDueTime'] = request.to_due_time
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
            action='QueryTodoTasks',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/list',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.QueryTodoTasksResponse(),
            await self.execute_async(params, req, runtime)
        )

    def query_todo_tasks(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryTodoTasksRequest,
    ) -> dingtalktodo__1__0_models.QueryTodoTasksResponse:
        """
        @summary 查询用户待办列表
        
        @param request: QueryTodoTasksRequest
        @return: QueryTodoTasksResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.QueryTodoTasksHeaders()
        return self.query_todo_tasks_with_options(union_id, request, headers, runtime)

    async def query_todo_tasks_async(
        self,
        union_id: str,
        request: dingtalktodo__1__0_models.QueryTodoTasksRequest,
    ) -> dingtalktodo__1__0_models.QueryTodoTasksResponse:
        """
        @summary 查询用户待办列表
        
        @param request: QueryTodoTasksRequest
        @return: QueryTodoTasksResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.QueryTodoTasksHeaders()
        return await self.query_todo_tasks_with_options_async(union_id, request, headers, runtime)

    def remove_biz_category_with_options(
        self,
        request: dingtalktodo__1__0_models.RemoveBizCategoryRequest,
        headers: dingtalktodo__1__0_models.RemoveBizCategoryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.RemoveBizCategoryResponse:
        """
        @summary 删除二级分类
        
        @param request: RemoveBizCategoryRequest
        @param headers: RemoveBizCategoryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: RemoveBizCategoryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.biz_category_id):
            query['bizCategoryId'] = request.biz_category_id
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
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
            action='RemoveBizCategory',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/apps/bizcategories',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.RemoveBizCategoryResponse(),
            self.execute(params, req, runtime)
        )

    async def remove_biz_category_with_options_async(
        self,
        request: dingtalktodo__1__0_models.RemoveBizCategoryRequest,
        headers: dingtalktodo__1__0_models.RemoveBizCategoryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.RemoveBizCategoryResponse:
        """
        @summary 删除二级分类
        
        @param request: RemoveBizCategoryRequest
        @param headers: RemoveBizCategoryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: RemoveBizCategoryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.biz_category_id):
            query['bizCategoryId'] = request.biz_category_id
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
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
            action='RemoveBizCategory',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/apps/bizcategories',
            method='DELETE',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.RemoveBizCategoryResponse(),
            await self.execute_async(params, req, runtime)
        )

    def remove_biz_category(
        self,
        request: dingtalktodo__1__0_models.RemoveBizCategoryRequest,
    ) -> dingtalktodo__1__0_models.RemoveBizCategoryResponse:
        """
        @summary 删除二级分类
        
        @param request: RemoveBizCategoryRequest
        @return: RemoveBizCategoryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.RemoveBizCategoryHeaders()
        return self.remove_biz_category_with_options(request, headers, runtime)

    async def remove_biz_category_async(
        self,
        request: dingtalktodo__1__0_models.RemoveBizCategoryRequest,
    ) -> dingtalktodo__1__0_models.RemoveBizCategoryResponse:
        """
        @summary 删除二级分类
        
        @param request: RemoveBizCategoryRequest
        @return: RemoveBizCategoryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.RemoveBizCategoryHeaders()
        return await self.remove_biz_category_with_options_async(request, headers, runtime)

    def set_biz_category_with_options(
        self,
        request: dingtalktodo__1__0_models.SetBizCategoryRequest,
        headers: dingtalktodo__1__0_models.SetBizCategoryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.SetBizCategoryResponse:
        """
        @summary 保存二级分类
        
        @param request: SetBizCategoryRequest
        @param headers: SetBizCategoryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SetBizCategoryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.biz_category_id):
            query['bizCategoryId'] = request.biz_category_id
        if not UtilClient.is_unset(request.description):
            query['description'] = request.description
        if not UtilClient.is_unset(request.name):
            query['name'] = request.name
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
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
            action='SetBizCategory',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/apps/bizcategories/save',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.SetBizCategoryResponse(),
            self.execute(params, req, runtime)
        )

    async def set_biz_category_with_options_async(
        self,
        request: dingtalktodo__1__0_models.SetBizCategoryRequest,
        headers: dingtalktodo__1__0_models.SetBizCategoryHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.SetBizCategoryResponse:
        """
        @summary 保存二级分类
        
        @param request: SetBizCategoryRequest
        @param headers: SetBizCategoryHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SetBizCategoryResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.biz_category_id):
            query['bizCategoryId'] = request.biz_category_id
        if not UtilClient.is_unset(request.description):
            query['description'] = request.description
        if not UtilClient.is_unset(request.name):
            query['name'] = request.name
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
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
            action='SetBizCategory',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/apps/bizcategories/save',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.SetBizCategoryResponse(),
            await self.execute_async(params, req, runtime)
        )

    def set_biz_category(
        self,
        request: dingtalktodo__1__0_models.SetBizCategoryRequest,
    ) -> dingtalktodo__1__0_models.SetBizCategoryResponse:
        """
        @summary 保存二级分类
        
        @param request: SetBizCategoryRequest
        @return: SetBizCategoryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.SetBizCategoryHeaders()
        return self.set_biz_category_with_options(request, headers, runtime)

    async def set_biz_category_async(
        self,
        request: dingtalktodo__1__0_models.SetBizCategoryRequest,
    ) -> dingtalktodo__1__0_models.SetBizCategoryResponse:
        """
        @summary 保存二级分类
        
        @param request: SetBizCategoryRequest
        @return: SetBizCategoryResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.SetBizCategoryHeaders()
        return await self.set_biz_category_with_options_async(request, headers, runtime)

    def set_org_config_with_options(
        self,
        request: dingtalktodo__1__0_models.SetOrgConfigRequest,
        headers: dingtalktodo__1__0_models.SetOrgConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.SetOrgConfigResponse:
        """
        @summary 保存企业配置
        
        @param request: SetOrgConfigRequest
        @param headers: SetOrgConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SetOrgConfigResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.app_display_style):
            body['appDisplayStyle'] = request.app_display_style
        if not UtilClient.is_unset(request.homepage_catalogs):
            body['homepageCatalogs'] = request.homepage_catalogs
        if not UtilClient.is_unset(request.operator_id):
            body['operatorId'] = request.operator_id
        if not UtilClient.is_unset(request.status):
            body['status'] = request.status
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
            action='SetOrgConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/organizations/configs/save',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.SetOrgConfigResponse(),
            self.execute(params, req, runtime)
        )

    async def set_org_config_with_options_async(
        self,
        request: dingtalktodo__1__0_models.SetOrgConfigRequest,
        headers: dingtalktodo__1__0_models.SetOrgConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.SetOrgConfigResponse:
        """
        @summary 保存企业配置
        
        @param request: SetOrgConfigRequest
        @param headers: SetOrgConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: SetOrgConfigResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.app_display_style):
            body['appDisplayStyle'] = request.app_display_style
        if not UtilClient.is_unset(request.homepage_catalogs):
            body['homepageCatalogs'] = request.homepage_catalogs
        if not UtilClient.is_unset(request.operator_id):
            body['operatorId'] = request.operator_id
        if not UtilClient.is_unset(request.status):
            body['status'] = request.status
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
            action='SetOrgConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/organizations/configs/save',
            method='POST',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.SetOrgConfigResponse(),
            await self.execute_async(params, req, runtime)
        )

    def set_org_config(
        self,
        request: dingtalktodo__1__0_models.SetOrgConfigRequest,
    ) -> dingtalktodo__1__0_models.SetOrgConfigResponse:
        """
        @summary 保存企业配置
        
        @param request: SetOrgConfigRequest
        @return: SetOrgConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.SetOrgConfigHeaders()
        return self.set_org_config_with_options(request, headers, runtime)

    async def set_org_config_async(
        self,
        request: dingtalktodo__1__0_models.SetOrgConfigRequest,
    ) -> dingtalktodo__1__0_models.SetOrgConfigResponse:
        """
        @summary 保存企业配置
        
        @param request: SetOrgConfigRequest
        @return: SetOrgConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.SetOrgConfigHeaders()
        return await self.set_org_config_with_options_async(request, headers, runtime)

    def update_personal_todo_task_with_options(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdatePersonalTodoTaskRequest,
        headers: dingtalktodo__1__0_models.UpdatePersonalTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdatePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份更新待办
        
        @param request: UpdatePersonalTodoTaskRequest
        @param headers: UpdatePersonalTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdatePersonalTodoTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.done):
            body['done'] = request.done
        if not UtilClient.is_unset(request.due_time):
            body['dueTime'] = request.due_time
        if not UtilClient.is_unset(request.executor_ids):
            body['executorIds'] = request.executor_ids
        if not UtilClient.is_unset(request.participant_ids):
            body['participantIds'] = request.participant_ids
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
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
            action='UpdatePersonalTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/me/tasks/{task_id}/update',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdatePersonalTodoTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def update_personal_todo_task_with_options_async(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdatePersonalTodoTaskRequest,
        headers: dingtalktodo__1__0_models.UpdatePersonalTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdatePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份更新待办
        
        @param request: UpdatePersonalTodoTaskRequest
        @param headers: UpdatePersonalTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdatePersonalTodoTaskResponse
        """
        UtilClient.validate_model(request)
        body = {}
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.done):
            body['done'] = request.done
        if not UtilClient.is_unset(request.due_time):
            body['dueTime'] = request.due_time
        if not UtilClient.is_unset(request.executor_ids):
            body['executorIds'] = request.executor_ids
        if not UtilClient.is_unset(request.participant_ids):
            body['participantIds'] = request.participant_ids
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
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
            action='UpdatePersonalTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/me/tasks/{task_id}/update',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdatePersonalTodoTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_personal_todo_task(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdatePersonalTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.UpdatePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份更新待办
        
        @param request: UpdatePersonalTodoTaskRequest
        @return: UpdatePersonalTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdatePersonalTodoTaskHeaders()
        return self.update_personal_todo_task_with_options(task_id, request, headers, runtime)

    async def update_personal_todo_task_async(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdatePersonalTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.UpdatePersonalTodoTaskResponse:
        """
        @summary 以用户个人身份更新待办
        
        @param request: UpdatePersonalTodoTaskRequest
        @return: UpdatePersonalTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdatePersonalTodoTaskHeaders()
        return await self.update_personal_todo_task_with_options_async(task_id, request, headers, runtime)

    def update_personal_todo_task_executor_status_with_options(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusRequest,
        headers: dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusResponse:
        """
        @summary 以用户个人身份更新自己作为执行者的状态
        
        @param request: UpdatePersonalTodoTaskExecutorStatusRequest
        @param headers: UpdatePersonalTodoTaskExecutorStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdatePersonalTodoTaskExecutorStatusResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.done):
            query['done'] = request.done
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
            action='UpdatePersonalTodoTaskExecutorStatus',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/me/tasks/{task_id}/updateExecutorStatus',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusResponse(),
            self.execute(params, req, runtime)
        )

    async def update_personal_todo_task_executor_status_with_options_async(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusRequest,
        headers: dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusResponse:
        """
        @summary 以用户个人身份更新自己作为执行者的状态
        
        @param request: UpdatePersonalTodoTaskExecutorStatusRequest
        @param headers: UpdatePersonalTodoTaskExecutorStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdatePersonalTodoTaskExecutorStatusResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.done):
            query['done'] = request.done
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
            action='UpdatePersonalTodoTaskExecutorStatus',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/me/tasks/{task_id}/updateExecutorStatus',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_personal_todo_task_executor_status(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusRequest,
    ) -> dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusResponse:
        """
        @summary 以用户个人身份更新自己作为执行者的状态
        
        @param request: UpdatePersonalTodoTaskExecutorStatusRequest
        @return: UpdatePersonalTodoTaskExecutorStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusHeaders()
        return self.update_personal_todo_task_executor_status_with_options(task_id, request, headers, runtime)

    async def update_personal_todo_task_executor_status_async(
        self,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusRequest,
    ) -> dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusResponse:
        """
        @summary 以用户个人身份更新自己作为执行者的状态
        
        @param request: UpdatePersonalTodoTaskExecutorStatusRequest
        @return: UpdatePersonalTodoTaskExecutorStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdatePersonalTodoTaskExecutorStatusHeaders()
        return await self.update_personal_todo_task_executor_status_with_options_async(task_id, request, headers, runtime)

    def update_todo_task_with_options(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTaskRequest,
        headers: dingtalktodo__1__0_models.UpdateTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdateTodoTaskResponse:
        """
        @summary 更新待办
        
        @param request: UpdateTodoTaskRequest
        @param headers: UpdateTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateTodoTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.content_field_list):
            body['contentFieldList'] = request.content_field_list
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.done):
            body['done'] = request.done
        if not UtilClient.is_unset(request.due_time):
            body['dueTime'] = request.due_time
        if not UtilClient.is_unset(request.executor_ids):
            body['executorIds'] = request.executor_ids
        if not UtilClient.is_unset(request.participant_ids):
            body['participantIds'] = request.participant_ids
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdateTodoTaskResponse(),
            self.execute(params, req, runtime)
        )

    async def update_todo_task_with_options_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTaskRequest,
        headers: dingtalktodo__1__0_models.UpdateTodoTaskHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdateTodoTaskResponse:
        """
        @summary 更新待办
        
        @param request: UpdateTodoTaskRequest
        @param headers: UpdateTodoTaskHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateTodoTaskResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.content_field_list):
            body['contentFieldList'] = request.content_field_list
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.done):
            body['done'] = request.done
        if not UtilClient.is_unset(request.due_time):
            body['dueTime'] = request.due_time
        if not UtilClient.is_unset(request.executor_ids):
            body['executorIds'] = request.executor_ids
        if not UtilClient.is_unset(request.participant_ids):
            body['participantIds'] = request.participant_ids
        if not UtilClient.is_unset(request.subject):
            body['subject'] = request.subject
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateTodoTask',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdateTodoTaskResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_todo_task(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.UpdateTodoTaskResponse:
        """
        @summary 更新待办
        
        @param request: UpdateTodoTaskRequest
        @return: UpdateTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdateTodoTaskHeaders()
        return self.update_todo_task_with_options(union_id, task_id, request, headers, runtime)

    async def update_todo_task_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTaskRequest,
    ) -> dingtalktodo__1__0_models.UpdateTodoTaskResponse:
        """
        @summary 更新待办
        
        @param request: UpdateTodoTaskRequest
        @return: UpdateTodoTaskResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdateTodoTaskHeaders()
        return await self.update_todo_task_with_options_async(union_id, task_id, request, headers, runtime)

    def update_todo_task_executor_status_with_options(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusRequest,
        headers: dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusResponse:
        """
        @summary 更新待办执行者状态
        
        @param request: UpdateTodoTaskExecutorStatusRequest
        @param headers: UpdateTodoTaskExecutorStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateTodoTaskExecutorStatusResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.executor_status_list):
            body['executorStatusList'] = request.executor_status_list
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateTodoTaskExecutorStatus',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}/executorStatus',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusResponse(),
            self.execute(params, req, runtime)
        )

    async def update_todo_task_executor_status_with_options_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusRequest,
        headers: dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusResponse:
        """
        @summary 更新待办执行者状态
        
        @param request: UpdateTodoTaskExecutorStatusRequest
        @param headers: UpdateTodoTaskExecutorStatusHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateTodoTaskExecutorStatusResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.executor_status_list):
            body['executorStatusList'] = request.executor_status_list
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateTodoTaskExecutorStatus',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/tasks/{task_id}/executorStatus',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_todo_task_executor_status(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusRequest,
    ) -> dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusResponse:
        """
        @summary 更新待办执行者状态
        
        @param request: UpdateTodoTaskExecutorStatusRequest
        @return: UpdateTodoTaskExecutorStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusHeaders()
        return self.update_todo_task_executor_status_with_options(union_id, task_id, request, headers, runtime)

    async def update_todo_task_executor_status_async(
        self,
        union_id: str,
        task_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusRequest,
    ) -> dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusResponse:
        """
        @summary 更新待办执行者状态
        
        @param request: UpdateTodoTaskExecutorStatusRequest
        @return: UpdateTodoTaskExecutorStatusResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdateTodoTaskExecutorStatusHeaders()
        return await self.update_todo_task_executor_status_with_options_async(union_id, task_id, request, headers, runtime)

    def update_todo_type_config_with_options(
        self,
        union_id: str,
        card_type_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTypeConfigRequest,
        headers: dingtalktodo__1__0_models.UpdateTodoTypeConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdateTodoTypeConfigResponse:
        """
        @summary 更新待办卡片类型配置
        
        @param request: UpdateTodoTypeConfigRequest
        @param headers: UpdateTodoTypeConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateTodoTypeConfigResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.action_list):
            body['actionList'] = request.action_list
        if not UtilClient.is_unset(request.card_type):
            body['cardType'] = request.card_type
        if not UtilClient.is_unset(request.content_field_list):
            body['contentFieldList'] = request.content_field_list
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.icon):
            body['icon'] = request.icon
        if not UtilClient.is_unset(request.pc_detail_url_open_mode):
            body['pcDetailUrlOpenMode'] = request.pc_detail_url_open_mode
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateTodoTypeConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/configs/types/{card_type_id}',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdateTodoTypeConfigResponse(),
            self.execute(params, req, runtime)
        )

    async def update_todo_type_config_with_options_async(
        self,
        union_id: str,
        card_type_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTypeConfigRequest,
        headers: dingtalktodo__1__0_models.UpdateTodoTypeConfigHeaders,
        runtime: util_models.RuntimeOptions,
    ) -> dingtalktodo__1__0_models.UpdateTodoTypeConfigResponse:
        """
        @summary 更新待办卡片类型配置
        
        @param request: UpdateTodoTypeConfigRequest
        @param headers: UpdateTodoTypeConfigHeaders
        @param runtime: runtime options for this request RuntimeOptions
        @return: UpdateTodoTypeConfigResponse
        """
        UtilClient.validate_model(request)
        query = {}
        if not UtilClient.is_unset(request.operator_id):
            query['operatorId'] = request.operator_id
        body = {}
        if not UtilClient.is_unset(request.action_list):
            body['actionList'] = request.action_list
        if not UtilClient.is_unset(request.card_type):
            body['cardType'] = request.card_type
        if not UtilClient.is_unset(request.content_field_list):
            body['contentFieldList'] = request.content_field_list
        if not UtilClient.is_unset(request.description):
            body['description'] = request.description
        if not UtilClient.is_unset(request.icon):
            body['icon'] = request.icon
        if not UtilClient.is_unset(request.pc_detail_url_open_mode):
            body['pcDetailUrlOpenMode'] = request.pc_detail_url_open_mode
        real_headers = {}
        if not UtilClient.is_unset(headers.common_headers):
            real_headers = headers.common_headers
        if not UtilClient.is_unset(headers.x_acs_dingtalk_access_token):
            real_headers['x-acs-dingtalk-access-token'] = UtilClient.to_jsonstring(headers.x_acs_dingtalk_access_token)
        req = open_api_models.OpenApiRequest(
            headers=real_headers,
            query=OpenApiUtilClient.query(query),
            body=OpenApiUtilClient.parse_to_map(body)
        )
        params = open_api_models.Params(
            action='UpdateTodoTypeConfig',
            version='todo_1.0',
            protocol='HTTP',
            pathname=f'/v1.0/todo/users/{union_id}/configs/types/{card_type_id}',
            method='PUT',
            auth_type='AK',
            style='ROA',
            req_body_type='none',
            body_type='json'
        )
        return TeaCore.from_map(
            dingtalktodo__1__0_models.UpdateTodoTypeConfigResponse(),
            await self.execute_async(params, req, runtime)
        )

    def update_todo_type_config(
        self,
        union_id: str,
        card_type_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTypeConfigRequest,
    ) -> dingtalktodo__1__0_models.UpdateTodoTypeConfigResponse:
        """
        @summary 更新待办卡片类型配置
        
        @param request: UpdateTodoTypeConfigRequest
        @return: UpdateTodoTypeConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdateTodoTypeConfigHeaders()
        return self.update_todo_type_config_with_options(union_id, card_type_id, request, headers, runtime)

    async def update_todo_type_config_async(
        self,
        union_id: str,
        card_type_id: str,
        request: dingtalktodo__1__0_models.UpdateTodoTypeConfigRequest,
    ) -> dingtalktodo__1__0_models.UpdateTodoTypeConfigResponse:
        """
        @summary 更新待办卡片类型配置
        
        @param request: UpdateTodoTypeConfigRequest
        @return: UpdateTodoTypeConfigResponse
        """
        runtime = util_models.RuntimeOptions()
        headers = dingtalktodo__1__0_models.UpdateTodoTypeConfigHeaders()
        return await self.update_todo_type_config_with_options_async(union_id, card_type_id, request, headers, runtime)
