<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0;

use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\AddAttendeeToEventGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\AddAttendeeToEventGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\AddAttendeeToEventGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\CreateEventGroupHeaders;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\CreateEventGroupRequest;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\CreateEventGroupResponse;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\SendInteractiveCardHeaders;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\SendInteractiveCardRequest;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\SendInteractiveCardResponse;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\SendSingleInteractiveCardHeaders;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\SendSingleInteractiveCardRequest;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\SendSingleInteractiveCardResponse;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\UpdateInteractiveCardHeaders;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\UpdateInteractiveCardRequest;
use AlibabaCloud\SDK\Dingtalk\Vproject_integration_1_0\Models\UpdateInteractiveCardResponse;
use AlibabaCloud\Tea\Utils\Utils;
use AlibabaCloud\Tea\Utils\Utils\RuntimeOptions;
use Darabonba\GatewayDingTalk\Client;
use Darabonba\OpenApi\Models\OpenApiRequest;
use Darabonba\OpenApi\Models\Params;
use Darabonba\OpenApi\OpenApiClient;

class Dingtalk extends OpenApiClient
{
    public function __construct($config)
    {
        parent::__construct($config);
        $this->_productId = 'dingtalk';
        $gatewayClient = new Client();
        $this->_spi = $gatewayClient;
        $this->_endpointRule = '';
        if (Utils::empty_($this->_endpoint)) {
            $this->_endpoint = 'api.dingtalk.com';
        }
    }

    /**
     * @summary 在项目事件会话中加人
     *  *
     * @param string                         $userId
     * @param string                         $groupId
     * @param AddAttendeeToEventGroupRequest $request AddAttendeeToEventGroupRequest
     * @param AddAttendeeToEventGroupHeaders $headers AddAttendeeToEventGroupHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return AddAttendeeToEventGroupResponse AddAttendeeToEventGroupResponse
     */
    public function addAttendeeToEventGroupWithOptions($userId, $groupId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'AddAttendeeToEventGroup',
            'version' => 'projectIntegration_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/projectIntegration/users/' . $userId . '/eventGroups/' . $groupId . '/members',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return AddAttendeeToEventGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 在项目事件会话中加人
     *  *
     * @param string                         $userId
     * @param string                         $groupId
     * @param AddAttendeeToEventGroupRequest $request AddAttendeeToEventGroupRequest
     *
     * @return AddAttendeeToEventGroupResponse AddAttendeeToEventGroupResponse
     */
    public function addAttendeeToEventGroup($userId, $groupId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddAttendeeToEventGroupHeaders([]);

        return $this->addAttendeeToEventGroupWithOptions($userId, $groupId, $request, $headers, $runtime);
    }

    /**
     * @summary 创建项目事件会话
     *  *
     * @param string                  $userId
     * @param CreateEventGroupRequest $request CreateEventGroupRequest
     * @param CreateEventGroupHeaders $headers CreateEventGroupHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateEventGroupResponse CreateEventGroupResponse
     */
    public function createEventGroupWithOptions($userId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'CreateEventGroup',
            'version' => 'projectIntegration_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/projectIntegration/users/' . $userId . '/eventGroups',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return CreateEventGroupResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建项目事件会话
     *  *
     * @param string                  $userId
     * @param CreateEventGroupRequest $request CreateEventGroupRequest
     *
     * @return CreateEventGroupResponse CreateEventGroupResponse
     */
    public function createEventGroup($userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateEventGroupHeaders([]);

        return $this->createEventGroupWithOptions($userId, $request, $headers, $runtime);
    }

    /**
     * @summary 在群会话发送项目卡片消息
     *  *
     * @param string                     $userId
     * @param SendInteractiveCardRequest $request SendInteractiveCardRequest
     * @param SendInteractiveCardHeaders $headers SendInteractiveCardHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return SendInteractiveCardResponse SendInteractiveCardResponse
     */
    public function sendInteractiveCardWithOptions($userId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'SendInteractiveCard',
            'version' => 'projectIntegration_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/projectIntegration/users/' . $userId . '/groupChatCardMessages',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return SendInteractiveCardResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 在群会话发送项目卡片消息
     *  *
     * @param string                     $userId
     * @param SendInteractiveCardRequest $request SendInteractiveCardRequest
     *
     * @return SendInteractiveCardResponse SendInteractiveCardResponse
     */
    public function sendInteractiveCard($userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SendInteractiveCardHeaders([]);

        return $this->sendInteractiveCardWithOptions($userId, $request, $headers, $runtime);
    }

    /**
     * @summary 单聊会话发送项目卡片消息
     *  *
     * @param string                           $userId
     * @param SendSingleInteractiveCardRequest $request SendSingleInteractiveCardRequest
     * @param SendSingleInteractiveCardHeaders $headers SendSingleInteractiveCardHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return SendSingleInteractiveCardResponse SendSingleInteractiveCardResponse
     */
    public function sendSingleInteractiveCardWithOptions($userId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'SendSingleInteractiveCard',
            'version' => 'projectIntegration_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/projectIntegration/users/' . $userId . '/singleChatCardMessages',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return SendSingleInteractiveCardResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 单聊会话发送项目卡片消息
     *  *
     * @param string                           $userId
     * @param SendSingleInteractiveCardRequest $request SendSingleInteractiveCardRequest
     *
     * @return SendSingleInteractiveCardResponse SendSingleInteractiveCardResponse
     */
    public function sendSingleInteractiveCard($userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SendSingleInteractiveCardHeaders([]);

        return $this->sendSingleInteractiveCardWithOptions($userId, $request, $headers, $runtime);
    }

    /**
     * @summary 更新项目卡片消息
     *  *
     * @param string                       $userId
     * @param UpdateInteractiveCardRequest $request UpdateInteractiveCardRequest
     * @param UpdateInteractiveCardHeaders $headers UpdateInteractiveCardHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateInteractiveCardResponse UpdateInteractiveCardResponse
     */
    public function updateInteractiveCardWithOptions($userId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
        ]);
        $params = new Params([
            'action' => 'UpdateInteractiveCard',
            'version' => 'projectIntegration_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/projectIntegration/users/' . $userId . '/cardMessages',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return UpdateInteractiveCardResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新项目卡片消息
     *  *
     * @param string                       $userId
     * @param UpdateInteractiveCardRequest $request UpdateInteractiveCardRequest
     *
     * @return UpdateInteractiveCardResponse UpdateInteractiveCardResponse
     */
    public function updateInteractiveCard($userId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateInteractiveCardHeaders([]);

        return $this->updateInteractiveCardWithOptions($userId, $request, $headers, $runtime);
    }
}
