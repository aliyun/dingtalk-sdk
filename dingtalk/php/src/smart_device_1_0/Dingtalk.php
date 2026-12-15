<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\AddDeviceVideoConferenceMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\AddDeviceVideoConferenceMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\AddDeviceVideoConferenceMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\ATMDeviceWorkNotifyHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\ATMDeviceWorkNotifyRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\ATMDeviceWorkNotifyResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\CreateDeviceVideoConferenceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\CreateDeviceVideoConferenceRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\CreateDeviceVideoConferenceResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\CreateExportDeviceStatisticTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\CreateExportDeviceStatisticTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\CreateExportDeviceStatisticTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\ExtractFacialFeatureHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\ExtractFacialFeatureRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\ExtractFacialFeatureResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\KickDeviceVideoConferenceMembersHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\KickDeviceVideoConferenceMembersRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\KickDeviceVideoConferenceMembersResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\MachineManagerUpdateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\MachineManagerUpdateRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\MachineManagerUpdateResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\MachineUsersUpdateHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\MachineUsersUpdateRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\MachineUsersUpdateResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\QueryDeviceVideoConferenceBookHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\QueryDeviceVideoConferenceBookRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\QueryDeviceVideoConferenceBookResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\RemoveUserFaceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\RemoveUserFaceRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\RemoveUserFaceResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\TextToImageHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\TextToImageRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\TextToImageResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\UpdateExportDeviceStatisticHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\UpdateExportDeviceStatisticRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\UpdateExportDeviceStatisticResponse;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\VoiceCloneHeaders;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\VoiceCloneRequest;
use AlibabaCloud\SDK\Dingtalk\Vsmart_device_1_0\Models\VoiceCloneResponse;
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
     * @summary 发送考勤机工作台消息
     *  *
     * @param ATMDeviceWorkNotifyRequest $request ATMDeviceWorkNotifyRequest
     * @param ATMDeviceWorkNotifyHeaders $headers ATMDeviceWorkNotifyHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return ATMDeviceWorkNotifyResponse ATMDeviceWorkNotifyResponse
     */
    public function aTMDeviceWorkNotifyWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->creatorCorpId)) {
            $body['creatorCorpId'] = $request->creatorCorpId;
        }
        if (!Utils::isUnset($request->creatorUnionId)) {
            $body['creatorUnionId'] = $request->creatorUnionId;
        }
        if (!Utils::isUnset($request->notifyType)) {
            $body['notifyType'] = $request->notifyType;
        }
        if (!Utils::isUnset($request->paramContent)) {
            $body['paramContent'] = $request->paramContent;
        }
        if (!Utils::isUnset($request->targetUrl)) {
            $body['targetUrl'] = $request->targetUrl;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'ATMDeviceWorkNotify',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/atm/notify',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ATMDeviceWorkNotifyResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 发送考勤机工作台消息
     *  *
     * @param ATMDeviceWorkNotifyRequest $request ATMDeviceWorkNotifyRequest
     *
     * @return ATMDeviceWorkNotifyResponse ATMDeviceWorkNotifyResponse
     */
    public function aTMDeviceWorkNotify($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ATMDeviceWorkNotifyHeaders([]);

        return $this->aTMDeviceWorkNotifyWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 添加硬件视频会议参会人
     *  *
     * @param string                                 $deviceId
     * @param string                                 $conferenceId
     * @param AddDeviceVideoConferenceMembersRequest $request      AddDeviceVideoConferenceMembersRequest
     * @param AddDeviceVideoConferenceMembersHeaders $headers      AddDeviceVideoConferenceMembersHeaders
     * @param RuntimeOptions                         $runtime      runtime options for this request RuntimeOptions
     *
     * @return AddDeviceVideoConferenceMembersResponse AddDeviceVideoConferenceMembersResponse
     */
    public function addDeviceVideoConferenceMembersWithOptions($deviceId, $conferenceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->userIds)) {
            $body['userIds'] = $request->userIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'AddDeviceVideoConferenceMembers',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/devices/' . $deviceId . '/videoConferences/' . $conferenceId . '/members',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'none',
        ]);

        return AddDeviceVideoConferenceMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 添加硬件视频会议参会人
     *  *
     * @param string                                 $deviceId
     * @param string                                 $conferenceId
     * @param AddDeviceVideoConferenceMembersRequest $request      AddDeviceVideoConferenceMembersRequest
     *
     * @return AddDeviceVideoConferenceMembersResponse AddDeviceVideoConferenceMembersResponse
     */
    public function addDeviceVideoConferenceMembers($deviceId, $conferenceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new AddDeviceVideoConferenceMembersHeaders([]);

        return $this->addDeviceVideoConferenceMembersWithOptions($deviceId, $conferenceId, $request, $headers, $runtime);
    }

    /**
     * @summary 创建硬件视频会议
     *  *
     * @param string                             $deviceId
     * @param CreateDeviceVideoConferenceRequest $request  CreateDeviceVideoConferenceRequest
     * @param CreateDeviceVideoConferenceHeaders $headers  CreateDeviceVideoConferenceHeaders
     * @param RuntimeOptions                     $runtime  runtime options for this request RuntimeOptions
     *
     * @return CreateDeviceVideoConferenceResponse CreateDeviceVideoConferenceResponse
     */
    public function createDeviceVideoConferenceWithOptions($deviceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->userIds)) {
            $body['userIds'] = $request->userIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreateDeviceVideoConference',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/devices/' . $deviceId . '/videoConferences',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return CreateDeviceVideoConferenceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建硬件视频会议
     *  *
     * @param string                             $deviceId
     * @param CreateDeviceVideoConferenceRequest $request  CreateDeviceVideoConferenceRequest
     *
     * @return CreateDeviceVideoConferenceResponse CreateDeviceVideoConferenceResponse
     */
    public function createDeviceVideoConference($deviceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateDeviceVideoConferenceHeaders([]);

        return $this->createDeviceVideoConferenceWithOptions($deviceId, $request, $headers, $runtime);
    }

    /**
     * @summary 创建导出设备数据任务
     *  *
     * @param CreateExportDeviceStatisticTaskRequest $request CreateExportDeviceStatisticTaskRequest
     * @param CreateExportDeviceStatisticTaskHeaders $headers CreateExportDeviceStatisticTaskHeaders
     * @param RuntimeOptions                         $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateExportDeviceStatisticTaskResponse CreateExportDeviceStatisticTaskResponse
     */
    public function createExportDeviceStatisticTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->aiSheetTemplateId)) {
            $body['aiSheetTemplateId'] = $request->aiSheetTemplateId;
        }
        if (!Utils::isUnset($request->creatorCorpId)) {
            $body['creatorCorpId'] = $request->creatorCorpId;
        }
        if (!Utils::isUnset($request->creatorUnionId)) {
            $body['creatorUnionId'] = $request->creatorUnionId;
        }
        if (!Utils::isUnset($request->taskName)) {
            $body['taskName'] = $request->taskName;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'CreateExportDeviceStatisticTask',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/statistic/create',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateExportDeviceStatisticTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建导出设备数据任务
     *  *
     * @param CreateExportDeviceStatisticTaskRequest $request CreateExportDeviceStatisticTaskRequest
     *
     * @return CreateExportDeviceStatisticTaskResponse CreateExportDeviceStatisticTaskResponse
     */
    public function createExportDeviceStatisticTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateExportDeviceStatisticTaskHeaders([]);

        return $this->createExportDeviceStatisticTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 基于企业员工照片为终端提取人脸识别特征
     *  *
     * @param ExtractFacialFeatureRequest $request ExtractFacialFeatureRequest
     * @param ExtractFacialFeatureHeaders $headers ExtractFacialFeatureHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return ExtractFacialFeatureResponse ExtractFacialFeatureResponse
     */
    public function extractFacialFeatureWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->mediaId)) {
            $body['mediaId'] = $request->mediaId;
        }
        if (!Utils::isUnset($request->userid)) {
            $body['userid'] = $request->userid;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'ExtractFacialFeature',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/faceRecognitions/features/extract',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return ExtractFacialFeatureResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 基于企业员工照片为终端提取人脸识别特征
     *  *
     * @param ExtractFacialFeatureRequest $request ExtractFacialFeatureRequest
     *
     * @return ExtractFacialFeatureResponse ExtractFacialFeatureResponse
     */
    public function extractFacialFeature($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ExtractFacialFeatureHeaders([]);

        return $this->extractFacialFeatureWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 踢出硬件视频会议参会人
     *  *
     * @param string                                  $deviceId
     * @param string                                  $conferenceId
     * @param KickDeviceVideoConferenceMembersRequest $request      KickDeviceVideoConferenceMembersRequest
     * @param KickDeviceVideoConferenceMembersHeaders $headers      KickDeviceVideoConferenceMembersHeaders
     * @param RuntimeOptions                          $runtime      runtime options for this request RuntimeOptions
     *
     * @return KickDeviceVideoConferenceMembersResponse KickDeviceVideoConferenceMembersResponse
     */
    public function kickDeviceVideoConferenceMembersWithOptions($deviceId, $conferenceId, $request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->userIds)) {
            $body['userIds'] = $request->userIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'KickDeviceVideoConferenceMembers',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/devices/' . $deviceId . '/videoConferences/' . $conferenceId . '/members/batchDelete',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'none',
        ]);

        return KickDeviceVideoConferenceMembersResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 踢出硬件视频会议参会人
     *  *
     * @param string                                  $deviceId
     * @param string                                  $conferenceId
     * @param KickDeviceVideoConferenceMembersRequest $request      KickDeviceVideoConferenceMembersRequest
     *
     * @return KickDeviceVideoConferenceMembersResponse KickDeviceVideoConferenceMembersResponse
     */
    public function kickDeviceVideoConferenceMembers($deviceId, $conferenceId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new KickDeviceVideoConferenceMembersHeaders([]);

        return $this->kickDeviceVideoConferenceMembersWithOptions($deviceId, $conferenceId, $request, $headers, $runtime);
    }

    /**
     * @summary 变更智能考勤机设备管理员
     *  *
     * @param MachineManagerUpdateRequest $request MachineManagerUpdateRequest
     * @param MachineManagerUpdateHeaders $headers MachineManagerUpdateHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return MachineManagerUpdateResponse MachineManagerUpdateResponse
     */
    public function machineManagerUpdateWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->atmManagerRightMap)) {
            $body['atmManagerRightMap'] = $request->atmManagerRightMap;
        }
        if (!Utils::isUnset($request->deviceId)) {
            $body['deviceId'] = $request->deviceId;
        }
        if (!Utils::isUnset($request->scopeDeptIds)) {
            $body['scopeDeptIds'] = $request->scopeDeptIds;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'MachineManagerUpdate',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/atmachines/managers',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return MachineManagerUpdateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 变更智能考勤机设备管理员
     *  *
     * @param MachineManagerUpdateRequest $request MachineManagerUpdateRequest
     *
     * @return MachineManagerUpdateResponse MachineManagerUpdateResponse
     */
    public function machineManagerUpdate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new MachineManagerUpdateHeaders([]);

        return $this->machineManagerUpdateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 变更智能考勤机员工
     *  *
     * @param MachineUsersUpdateRequest $request MachineUsersUpdateRequest
     * @param MachineUsersUpdateHeaders $headers MachineUsersUpdateHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return MachineUsersUpdateResponse MachineUsersUpdateResponse
     */
    public function machineUsersUpdateWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->addDeptIds)) {
            $body['addDeptIds'] = $request->addDeptIds;
        }
        if (!Utils::isUnset($request->addUserIds)) {
            $body['addUserIds'] = $request->addUserIds;
        }
        if (!Utils::isUnset($request->delDeptIds)) {
            $body['delDeptIds'] = $request->delDeptIds;
        }
        if (!Utils::isUnset($request->delUserIds)) {
            $body['delUserIds'] = $request->delUserIds;
        }
        if (!Utils::isUnset($request->devIds)) {
            $body['devIds'] = $request->devIds;
        }
        if (!Utils::isUnset($request->deviceIds)) {
            $body['deviceIds'] = $request->deviceIds;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'MachineUsersUpdate',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/atmachines/users',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'none',
        ]);

        return MachineUsersUpdateResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 变更智能考勤机员工
     *  *
     * @param MachineUsersUpdateRequest $request MachineUsersUpdateRequest
     *
     * @return MachineUsersUpdateResponse MachineUsersUpdateResponse
     */
    public function machineUsersUpdate($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new MachineUsersUpdateHeaders([]);

        return $this->machineUsersUpdateWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询硬件视频会议预约信息
     *  *
     * @param string                                $deviceId
     * @param string                                $bookId
     * @param QueryDeviceVideoConferenceBookRequest $request  QueryDeviceVideoConferenceBookRequest
     * @param QueryDeviceVideoConferenceBookHeaders $headers  QueryDeviceVideoConferenceBookHeaders
     * @param RuntimeOptions                        $runtime  runtime options for this request RuntimeOptions
     *
     * @return QueryDeviceVideoConferenceBookResponse QueryDeviceVideoConferenceBookResponse
     */
    public function queryDeviceVideoConferenceBookWithOptions($deviceId, $bookId, $request, $headers, $runtime)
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
            'action' => 'QueryDeviceVideoConferenceBook',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/devices/' . $deviceId . '/books/' . $bookId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'json',
            'bodyType' => 'json',
        ]);

        return QueryDeviceVideoConferenceBookResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询硬件视频会议预约信息
     *  *
     * @param string                                $deviceId
     * @param string                                $bookId
     * @param QueryDeviceVideoConferenceBookRequest $request  QueryDeviceVideoConferenceBookRequest
     *
     * @return QueryDeviceVideoConferenceBookResponse QueryDeviceVideoConferenceBookResponse
     */
    public function queryDeviceVideoConferenceBook($deviceId, $bookId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryDeviceVideoConferenceBookHeaders([]);

        return $this->queryDeviceVideoConferenceBookWithOptions($deviceId, $bookId, $request, $headers, $runtime);
    }

    /**
     * @summary 删除用户的人脸底图
     *  *
     * @param RemoveUserFaceRequest $request RemoveUserFaceRequest
     * @param RemoveUserFaceHeaders $headers RemoveUserFaceHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return RemoveUserFaceResponse RemoveUserFaceResponse
     */
    public function removeUserFaceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->userId)) {
            $query['userId'] = $request->userId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'query' => OpenApiUtilClient::query($query),
        ]);
        $params = new Params([
            'action' => 'RemoveUserFace',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/faceRecognitions/feature',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return RemoveUserFaceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除用户的人脸底图
     *  *
     * @param RemoveUserFaceRequest $request RemoveUserFaceRequest
     *
     * @return RemoveUserFaceResponse RemoveUserFaceResponse
     */
    public function removeUserFace($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new RemoveUserFaceHeaders([]);

        return $this->removeUserFaceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 文生图开放接口
     *  *
     * @param TextToImageRequest $request TextToImageRequest
     * @param TextToImageHeaders $headers TextToImageHeaders
     * @param RuntimeOptions     $runtime runtime options for this request RuntimeOptions
     *
     * @return TextToImageResponse TextToImageResponse
     */
    public function textToImageWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->modelId)) {
            $body['modelId'] = $request->modelId;
        }
        if (!Utils::isUnset($request->pictureNum)) {
            $body['pictureNum'] = $request->pictureNum;
        }
        if (!Utils::isUnset($request->pictureSize)) {
            $body['pictureSize'] = $request->pictureSize;
        }
        if (!Utils::isUnset($request->query)) {
            $body['query'] = $request->query;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'TextToImage',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/textToImages/generate',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return TextToImageResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 文生图开放接口
     *  *
     * @param TextToImageRequest $request TextToImageRequest
     *
     * @return TextToImageResponse TextToImageResponse
     */
    public function textToImage($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new TextToImageHeaders([]);

        return $this->textToImageWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新导出设备数据
     *  *
     * @param UpdateExportDeviceStatisticRequest $request UpdateExportDeviceStatisticRequest
     * @param UpdateExportDeviceStatisticHeaders $headers UpdateExportDeviceStatisticHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateExportDeviceStatisticResponse UpdateExportDeviceStatisticResponse
     */
    public function updateExportDeviceStatisticWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->creatorCorpId)) {
            $body['creatorCorpId'] = $request->creatorCorpId;
        }
        if (!Utils::isUnset($request->creatorUnionId)) {
            $body['creatorUnionId'] = $request->creatorUnionId;
        }
        if (!Utils::isUnset($request->records)) {
            $body['records'] = $request->records;
        }
        if (!Utils::isUnset($request->taskId)) {
            $body['taskId'] = $request->taskId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'UpdateExportDeviceStatistic',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/statistic',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateExportDeviceStatisticResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新导出设备数据
     *  *
     * @param UpdateExportDeviceStatisticRequest $request UpdateExportDeviceStatisticRequest
     *
     * @return UpdateExportDeviceStatisticResponse UpdateExportDeviceStatisticResponse
     */
    public function updateExportDeviceStatistic($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateExportDeviceStatisticHeaders([]);

        return $this->updateExportDeviceStatisticWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 音频复刻
     *  *
     * @param VoiceCloneRequest $request VoiceCloneRequest
     * @param VoiceCloneHeaders $headers VoiceCloneHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return VoiceCloneResponse VoiceCloneResponse
     */
    public function voiceCloneWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->text)) {
            $body['text'] = $request->text;
        }
        if (!Utils::isUnset($request->userId)) {
            $body['userId'] = $request->userId;
        }
        if (!Utils::isUnset($request->voiceId)) {
            $body['voiceId'] = $request->voiceId;
        }
        $realHeaders = [];
        if (!Utils::isUnset($headers->commonHeaders)) {
            $realHeaders = $headers->commonHeaders;
        }
        if (!Utils::isUnset($headers->xAcsDingtalkAccessToken)) {
            $realHeaders['x-acs-dingtalk-access-token'] = Utils::toJSONString($headers->xAcsDingtalkAccessToken);
        }
        $req = new OpenApiRequest([
            'headers' => $realHeaders,
            'body' => OpenApiUtilClient::parseToMap($body),
        ]);
        $params = new Params([
            'action' => 'VoiceClone',
            'version' => 'smartDevice_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/smartDevice/voices/clone',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return VoiceCloneResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 音频复刻
     *  *
     * @param VoiceCloneRequest $request VoiceCloneRequest
     *
     * @return VoiceCloneResponse VoiceCloneResponse
     */
    public function voiceClone($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new VoiceCloneHeaders([]);

        return $this->voiceCloneWithOptions($request, $headers, $runtime);
    }
}
