<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0;

use AlibabaCloud\OpenApiUtil\OpenApiUtilClient;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchQueryA1IndustryDeviceBindingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchQueryA1IndustryDeviceBindingRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchQueryA1IndustryDeviceBindingResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchQueryUserDeviceStatusHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchQueryUserDeviceStatusRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchQueryUserDeviceStatusResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchUpdateDeviceCutCustomerSwitchHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchUpdateDeviceCutCustomerSwitchRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchUpdateDeviceCutCustomerSwitchResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BatchUpdateDeviceCutCustomerSwitchShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BindKanjianRecordTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BindKanjianRecordTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\BindKanjianRecordTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ControlRecordingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ControlRecordingRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ControlRecordingResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateAsrTranscriptionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateAsrTranscriptionRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateAsrTranscriptionResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateKanjianTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateKanjianTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateKanjianTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateRecordingScheduleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateRecordingScheduleRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateRecordingScheduleResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\CreateTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\DeleteKanjianTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\DeleteKanjianTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\DeleteKanjianTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\DeleteRecordingScheduleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\DeleteRecordingScheduleRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\DeleteRecordingScheduleResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetA1DeviceBindingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetA1DeviceBindingRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetA1DeviceBindingResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetA1DeviceDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetA1DeviceDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetA1DeviceDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAsrTranscriptionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAsrTranscriptionRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAsrTranscriptionResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioFileDownloadInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioFileDownloadInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioFileDownloadInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioFileInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioFileInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioFileInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioTranscriptHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioTranscriptRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetAudioTranscriptResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetCustomerInfoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetCustomerInfoRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetCustomerInfoResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetCustomerInsightHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetCustomerInsightRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetCustomerInsightResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianDeviceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianDeviceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianDeviceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianRecordHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianRecordRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianRecordResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetRecordingScheduleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetRecordingScheduleRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetRecordingScheduleResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceChapterSummaryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceChapterSummaryRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceChapterSummaryResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceChatSummaryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceChatSummaryRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceChatSummaryResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceQualityInspectionHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceQualityInspectionRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceQualityInspectionResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceRecordHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceRecordRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceRecordResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceRecordTranscriptHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceRecordTranscriptRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetServiceRecordTranscriptResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetSolutionConfigHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetSolutionConfigRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetSolutionConfigResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTeamMemberHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTeamMemberRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTeamMemberResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTranscriptSummaryHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTranscriptSummaryRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetTranscriptSummaryResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListA1DeviceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListA1DeviceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListA1DeviceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListA1IndustryUserDevicesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListA1IndustryUserDevicesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListA1IndustryUserDevicesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListCustomerHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListCustomerRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListCustomerResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListDeviceHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListDeviceRecordingDurationHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListDeviceRecordingDurationRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListDeviceRecordingDurationResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListDeviceRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListDeviceResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianDevicesHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianDevicesRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianDevicesResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianRecordsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianRecordsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianRecordsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianTasksHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianTasksRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianTasksResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListServiceRecordHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListServiceRecordRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListServiceRecordResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListServiceTodoHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListServiceTodoRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListServiceTodoResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ManageTeamMemberHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ManageTeamMemberRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ManageTeamMemberResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\PageKanjianRecordAnalysisHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\PageKanjianRecordAnalysisRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\PageKanjianRecordAnalysisResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\PageKanjianRecordProcessHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\PageKanjianRecordProcessRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\PageKanjianRecordProcessResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryAsrTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryAsrTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryAsrTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryAudioFileHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryAudioFileRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryAudioFileResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryDeviceDetailHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryDeviceDetailRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryDeviceDetailResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryDeviceStatusHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryDeviceStatusRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryDeviceStatusResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryFileInfoByMinutesIdHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryFileInfoByMinutesIdRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryFileInfoByMinutesIdResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryRawAudioFileHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryRawAudioFileRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryRawAudioFileResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QuerySalesInsightsHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QuerySalesInsightsRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QuerySalesInsightsResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QuerySalesInsightsShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryServiceRecordLocationHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryServiceRecordLocationRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryServiceRecordLocationResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryServiceRecordLocationShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryStaffStatisticDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryStaffStatisticDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryStaffStatisticDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryUserBindDeviceLocationHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryUserBindDeviceLocationRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryUserBindDeviceLocationResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryUserBindDeviceLocationShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryUserDeviceLocationHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryUserDeviceLocationRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\QueryUserDeviceLocationResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\StartKanjianRecordingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\StartKanjianRecordingRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\StartKanjianRecordingResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\StopKanjianRecordingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\StopKanjianRecordingRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\StopKanjianRecordingResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitAgentTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitAgentTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitAgentTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitAsrTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitAsrTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitAsrTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitCustomerSplitDataHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitCustomerSplitDataRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitCustomerSplitDataResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitCustomerSplitDataShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitKanjianRecordHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitKanjianRecordRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\SubmitKanjianRecordResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateDeviceBindingHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateDeviceBindingRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateDeviceBindingResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateKanjianTaskHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateKanjianTaskRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateKanjianTaskResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateRecordingScheduleHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateRecordingScheduleRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateRecordingScheduleResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateServiceRecordHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateServiceRecordRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateServiceRecordResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateServiceRecordRestrictHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateServiceRecordRestrictRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateServiceRecordRestrictResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateServiceRecordRestrictShrinkRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateTeamHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateTeamRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\UpdateTeamResponse;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\VideoCustomerSplitHeaders;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\VideoCustomerSplitRequest;
use AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\VideoCustomerSplitResponse;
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
     * @summary 批量查询行业应用范围内 A1 设备绑定关系
     *  *
     * @param BatchQueryA1IndustryDeviceBindingRequest $request BatchQueryA1IndustryDeviceBindingRequest
     * @param BatchQueryA1IndustryDeviceBindingHeaders $headers BatchQueryA1IndustryDeviceBindingHeaders
     * @param RuntimeOptions                           $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchQueryA1IndustryDeviceBindingResponse BatchQueryA1IndustryDeviceBindingResponse
     */
    public function batchQueryA1IndustryDeviceBindingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->snList)) {
            $body['snList'] = $request->snList;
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
            'action' => 'BatchQueryA1IndustryDeviceBinding',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/a1/industry/devices/binding/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchQueryA1IndustryDeviceBindingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询行业应用范围内 A1 设备绑定关系
     *  *
     * @param BatchQueryA1IndustryDeviceBindingRequest $request BatchQueryA1IndustryDeviceBindingRequest
     *
     * @return BatchQueryA1IndustryDeviceBindingResponse BatchQueryA1IndustryDeviceBindingResponse
     */
    public function batchQueryA1IndustryDeviceBinding($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchQueryA1IndustryDeviceBindingHeaders([]);

        return $this->batchQueryA1IndustryDeviceBindingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 按 userId 列表批量查询用户绑定设备的状态
     *  *
     * @param BatchQueryUserDeviceStatusRequest $request BatchQueryUserDeviceStatusRequest
     * @param BatchQueryUserDeviceStatusHeaders $headers BatchQueryUserDeviceStatusHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchQueryUserDeviceStatusResponse BatchQueryUserDeviceStatusResponse
     */
    public function batchQueryUserDeviceStatusWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->userIdList)) {
            $body['userIdList'] = $request->userIdList;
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
            'action' => 'BatchQueryUserDeviceStatus',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/device/batchQueryUserDeviceStatus',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchQueryUserDeviceStatusResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 按 userId 列表批量查询用户绑定设备的状态
     *  *
     * @param BatchQueryUserDeviceStatusRequest $request BatchQueryUserDeviceStatusRequest
     *
     * @return BatchQueryUserDeviceStatusResponse BatchQueryUserDeviceStatusResponse
     */
    public function batchQueryUserDeviceStatus($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchQueryUserDeviceStatusHeaders([]);

        return $this->batchQueryUserDeviceStatusWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量设置设备的切客开关状态
     *  *
     * @param BatchUpdateDeviceCutCustomerSwitchRequest $tmpReq  BatchUpdateDeviceCutCustomerSwitchRequest
     * @param BatchUpdateDeviceCutCustomerSwitchHeaders $headers BatchUpdateDeviceCutCustomerSwitchHeaders
     * @param RuntimeOptions                            $runtime runtime options for this request RuntimeOptions
     *
     * @return BatchUpdateDeviceCutCustomerSwitchResponse BatchUpdateDeviceCutCustomerSwitchResponse
     */
    public function batchUpdateDeviceCutCustomerSwitchWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new BatchUpdateDeviceCutCustomerSwitchShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->snList)) {
            $request->snListShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->snList, 'snList', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->enabled)) {
            $query['enabled'] = $request->enabled;
        }
        if (!Utils::isUnset($request->snListShrink)) {
            $query['snList'] = $request->snListShrink;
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
            'action' => 'BatchUpdateDeviceCutCustomerSwitch',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices/cutcustomer/switch',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BatchUpdateDeviceCutCustomerSwitchResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量设置设备的切客开关状态
     *  *
     * @param BatchUpdateDeviceCutCustomerSwitchRequest $request BatchUpdateDeviceCutCustomerSwitchRequest
     *
     * @return BatchUpdateDeviceCutCustomerSwitchResponse BatchUpdateDeviceCutCustomerSwitchResponse
     */
    public function batchUpdateDeviceCutCustomerSwitch($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BatchUpdateDeviceCutCustomerSwitchHeaders([]);

        return $this->batchUpdateDeviceCutCustomerSwitchWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 看鉴记录绑定主任务进行AI分析
     *  *
     * @param BindKanjianRecordTaskRequest $request BindKanjianRecordTaskRequest
     * @param BindKanjianRecordTaskHeaders $headers BindKanjianRecordTaskHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return BindKanjianRecordTaskResponse BindKanjianRecordTaskResponse
     */
    public function bindKanjianRecordTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->mainTaskId)) {
            $body['mainTaskId'] = $request->mainTaskId;
        }
        if (!Utils::isUnset($request->operatorUserId)) {
            $body['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->recordId)) {
            $body['recordId'] = $request->recordId;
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
            'action' => 'BindKanjianRecordTask',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/records/task',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return BindKanjianRecordTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 看鉴记录绑定主任务进行AI分析
     *  *
     * @param BindKanjianRecordTaskRequest $request BindKanjianRecordTaskRequest
     *
     * @return BindKanjianRecordTaskResponse BindKanjianRecordTaskResponse
     */
    public function bindKanjianRecordTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new BindKanjianRecordTaskHeaders([]);

        return $this->bindKanjianRecordTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 设备录音启停控制
     *  *
     * @param ControlRecordingRequest $request ControlRecordingRequest
     * @param ControlRecordingHeaders $headers ControlRecordingHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return ControlRecordingResponse ControlRecordingResponse
     */
    public function controlRecordingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->action)) {
            $body['action'] = $request->action;
        }
        if (!Utils::isUnset($request->agree)) {
            $body['agree'] = $request->agree;
        }
        if (!Utils::isUnset($request->outBizData)) {
            $body['outBizData'] = $request->outBizData;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $body['teamCode'] = $request->teamCode;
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
            'action' => 'ControlRecording',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices/recording/control',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ControlRecordingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 设备录音启停控制
     *  *
     * @param ControlRecordingRequest $request ControlRecordingRequest
     *
     * @return ControlRecordingResponse ControlRecordingResponse
     */
    public function controlRecording($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ControlRecordingHeaders([]);

        return $this->controlRecordingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建ASR离线转写任务
     *  *
     * @param CreateAsrTranscriptionRequest $request CreateAsrTranscriptionRequest
     * @param CreateAsrTranscriptionHeaders $headers CreateAsrTranscriptionHeaders
     * @param RuntimeOptions                $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateAsrTranscriptionResponse CreateAsrTranscriptionResponse
     */
    public function createAsrTranscriptionWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizKey)) {
            $body['bizKey'] = $request->bizKey;
        }
        if (!Utils::isUnset($request->phrases)) {
            $body['phrases'] = $request->phrases;
        }
        if (!Utils::isUnset($request->url)) {
            $body['url'] = $request->url;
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
            'action' => 'CreateAsrTranscription',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/asr/transcriptions',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateAsrTranscriptionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建ASR离线转写任务
     *  *
     * @param CreateAsrTranscriptionRequest $request CreateAsrTranscriptionRequest
     *
     * @return CreateAsrTranscriptionResponse CreateAsrTranscriptionResponse
     */
    public function createAsrTranscription($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateAsrTranscriptionHeaders([]);

        return $this->createAsrTranscriptionWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建看鉴任务
     *  *
     * @param CreateKanjianTaskRequest $request CreateKanjianTaskRequest
     * @param CreateKanjianTaskHeaders $headers CreateKanjianTaskHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateKanjianTaskResponse CreateKanjianTaskResponse
     */
    public function createKanjianTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->adminUserIds)) {
            $body['adminUserIds'] = $request->adminUserIds;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->executorUserIds)) {
            $body['executorUserIds'] = $request->executorUserIds;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->operatorUserId)) {
            $body['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->reportContent)) {
            $body['reportContent'] = $request->reportContent;
        }
        if (!Utils::isUnset($request->reportFields)) {
            $body['reportFields'] = $request->reportFields;
        }
        if (!Utils::isUnset($request->subTasks)) {
            $body['subTasks'] = $request->subTasks;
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
            'action' => 'CreateKanjianTask',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/tasks',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateKanjianTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建看鉴任务
     *  *
     * @param CreateKanjianTaskRequest $request CreateKanjianTaskRequest
     *
     * @return CreateKanjianTaskResponse CreateKanjianTaskResponse
     */
    public function createKanjianTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateKanjianTaskHeaders([]);

        return $this->createKanjianTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建录制计划
     *  *
     * @param CreateRecordingScheduleRequest $request CreateRecordingScheduleRequest
     * @param CreateRecordingScheduleHeaders $headers CreateRecordingScheduleHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateRecordingScheduleResponse CreateRecordingScheduleResponse
     */
    public function createRecordingScheduleWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->schedules)) {
            $body['schedules'] = $request->schedules;
        }
        if (!Utils::isUnset($request->sn)) {
            $body['sn'] = $request->sn;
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
            'action' => 'CreateRecordingSchedule',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices/recording/schedules',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateRecordingScheduleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建录制计划
     *  *
     * @param CreateRecordingScheduleRequest $request CreateRecordingScheduleRequest
     *
     * @return CreateRecordingScheduleResponse CreateRecordingScheduleResponse
     */
    public function createRecordingSchedule($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateRecordingScheduleHeaders([]);

        return $this->createRecordingScheduleWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 创建团队
     *  *
     * @param CreateTeamRequest $request CreateTeamRequest
     * @param CreateTeamHeaders $headers CreateTeamHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return CreateTeamResponse CreateTeamResponse
     */
    public function createTeamWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->adminUserIds)) {
            $body['adminUserIds'] = $request->adminUserIds;
        }
        if (!Utils::isUnset($request->dialectCode)) {
            $body['dialectCode'] = $request->dialectCode;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->parentTeamCode)) {
            $body['parentTeamCode'] = $request->parentTeamCode;
        }
        if (!Utils::isUnset($request->sceneCodes)) {
            $body['sceneCodes'] = $request->sceneCodes;
        }
        if (!Utils::isUnset($request->solutionCode)) {
            $body['solutionCode'] = $request->solutionCode;
        }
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
            'action' => 'CreateTeam',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/teams',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return CreateTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 创建团队
     *  *
     * @param CreateTeamRequest $request CreateTeamRequest
     *
     * @return CreateTeamResponse CreateTeamResponse
     */
    public function createTeam($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new CreateTeamHeaders([]);

        return $this->createTeamWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除看鉴任务
     *  *
     * @param DeleteKanjianTaskRequest $request DeleteKanjianTaskRequest
     * @param DeleteKanjianTaskHeaders $headers DeleteKanjianTaskHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteKanjianTaskResponse DeleteKanjianTaskResponse
     */
    public function deleteKanjianTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->operatorUserId)) {
            $query['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->taskId)) {
            $query['taskId'] = $request->taskId;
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
            'action' => 'DeleteKanjianTask',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/tasks',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteKanjianTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除看鉴任务
     *  *
     * @param DeleteKanjianTaskRequest $request DeleteKanjianTaskRequest
     *
     * @return DeleteKanjianTaskResponse DeleteKanjianTaskResponse
     */
    public function deleteKanjianTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteKanjianTaskHeaders([]);

        return $this->deleteKanjianTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 删除录制计划
     *  *
     * @param string                         $taskId
     * @param DeleteRecordingScheduleRequest $request DeleteRecordingScheduleRequest
     * @param DeleteRecordingScheduleHeaders $headers DeleteRecordingScheduleHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return DeleteRecordingScheduleResponse DeleteRecordingScheduleResponse
     */
    public function deleteRecordingScheduleWithOptions($taskId, $request, $headers, $runtime)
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
            'action' => 'DeleteRecordingSchedule',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices/recording/schedules/' . $taskId . '',
            'method' => 'DELETE',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return DeleteRecordingScheduleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 删除录制计划
     *  *
     * @param string                         $taskId
     * @param DeleteRecordingScheduleRequest $request DeleteRecordingScheduleRequest
     *
     * @return DeleteRecordingScheduleResponse DeleteRecordingScheduleResponse
     */
    public function deleteRecordingSchedule($taskId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new DeleteRecordingScheduleHeaders([]);

        return $this->deleteRecordingScheduleWithOptions($taskId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取 A1 系列企业设备当前绑定关系
     *  *
     * @param GetA1DeviceBindingRequest $request GetA1DeviceBindingRequest
     * @param GetA1DeviceBindingHeaders $headers GetA1DeviceBindingHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return GetA1DeviceBindingResponse GetA1DeviceBindingResponse
     */
    public function getA1DeviceBindingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->sn)) {
            $body['sn'] = $request->sn;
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
            'action' => 'GetA1DeviceBinding',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/a1/devices/binding/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetA1DeviceBindingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取 A1 系列企业设备当前绑定关系
     *  *
     * @param GetA1DeviceBindingRequest $request GetA1DeviceBindingRequest
     *
     * @return GetA1DeviceBindingResponse GetA1DeviceBindingResponse
     */
    public function getA1DeviceBinding($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetA1DeviceBindingHeaders([]);

        return $this->getA1DeviceBindingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取 A1 系列企业设备详情
     *  *
     * @param GetA1DeviceDetailRequest $request GetA1DeviceDetailRequest
     * @param GetA1DeviceDetailHeaders $headers GetA1DeviceDetailHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return GetA1DeviceDetailResponse GetA1DeviceDetailResponse
     */
    public function getA1DeviceDetailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->sn)) {
            $body['sn'] = $request->sn;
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
            'action' => 'GetA1DeviceDetail',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/a1/devices/info/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetA1DeviceDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取 A1 系列企业设备详情
     *  *
     * @param GetA1DeviceDetailRequest $request GetA1DeviceDetailRequest
     *
     * @return GetA1DeviceDetailResponse GetA1DeviceDetailResponse
     */
    public function getA1DeviceDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetA1DeviceDetailHeaders([]);

        return $this->getA1DeviceDetailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询ASR转写结果
     *  *
     * @param GetAsrTranscriptionRequest $request GetAsrTranscriptionRequest
     * @param GetAsrTranscriptionHeaders $headers GetAsrTranscriptionHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAsrTranscriptionResponse GetAsrTranscriptionResponse
     */
    public function getAsrTranscriptionWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->taskId)) {
            $query['taskId'] = $request->taskId;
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
            'action' => 'GetAsrTranscription',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/asr/transcriptions',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetAsrTranscriptionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询ASR转写结果
     *  *
     * @param GetAsrTranscriptionRequest $request GetAsrTranscriptionRequest
     *
     * @return GetAsrTranscriptionResponse GetAsrTranscriptionResponse
     */
    public function getAsrTranscription($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAsrTranscriptionHeaders([]);

        return $this->getAsrTranscriptionWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取音频文件下载地址
     *  *
     * @param GetAudioFileDownloadInfoRequest $request GetAudioFileDownloadInfoRequest
     * @param GetAudioFileDownloadInfoHeaders $headers GetAudioFileDownloadInfoHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAudioFileDownloadInfoResponse GetAudioFileDownloadInfoResponse
     */
    public function getAudioFileDownloadInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deviceType)) {
            $body['deviceType'] = $request->deviceType;
        }
        if (!Utils::isUnset($request->fileId)) {
            $body['fileId'] = $request->fileId;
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
            'action' => 'GetAudioFileDownloadInfo',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/device/audio/download',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetAudioFileDownloadInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取音频文件下载地址
     *  *
     * @param GetAudioFileDownloadInfoRequest $request GetAudioFileDownloadInfoRequest
     *
     * @return GetAudioFileDownloadInfoResponse GetAudioFileDownloadInfoResponse
     */
    public function getAudioFileDownloadInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAudioFileDownloadInfoHeaders([]);

        return $this->getAudioFileDownloadInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取音频文件信息
     *  *
     * @param GetAudioFileInfoRequest $request GetAudioFileInfoRequest
     * @param GetAudioFileInfoHeaders $headers GetAudioFileInfoHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAudioFileInfoResponse GetAudioFileInfoResponse
     */
    public function getAudioFileInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deviceType)) {
            $body['deviceType'] = $request->deviceType;
        }
        if (!Utils::isUnset($request->fileId)) {
            $body['fileId'] = $request->fileId;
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
            'action' => 'GetAudioFileInfo',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/device/audio/get',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetAudioFileInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取音频文件信息
     *  *
     * @param GetAudioFileInfoRequest $request GetAudioFileInfoRequest
     *
     * @return GetAudioFileInfoResponse GetAudioFileInfoResponse
     */
    public function getAudioFileInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAudioFileInfoHeaders([]);

        return $this->getAudioFileInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取音频转写信息
     *  *
     * @param string                    $fileId
     * @param GetAudioTranscriptRequest $request GetAudioTranscriptRequest
     * @param GetAudioTranscriptHeaders $headers GetAudioTranscriptHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return GetAudioTranscriptResponse GetAudioTranscriptResponse
     */
    public function getAudioTranscriptWithOptions($fileId, $request, $headers, $runtime)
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
            'action' => 'GetAudioTranscript',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/audio/raw/files/' . $fileId . '/transcripts',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetAudioTranscriptResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取音频转写信息
     *  *
     * @param string                    $fileId
     * @param GetAudioTranscriptRequest $request GetAudioTranscriptRequest
     *
     * @return GetAudioTranscriptResponse GetAudioTranscriptResponse
     */
    public function getAudioTranscript($fileId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetAudioTranscriptHeaders([]);

        return $this->getAudioTranscriptWithOptions($fileId, $request, $headers, $runtime);
    }

    /**
     * @summary 查询客户数据
     *  *
     * @param GetCustomerInfoRequest $request GetCustomerInfoRequest
     * @param GetCustomerInfoHeaders $headers GetCustomerInfoHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return GetCustomerInfoResponse GetCustomerInfoResponse
     */
    public function getCustomerInfoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->customerId)) {
            $query['customerId'] = $request->customerId;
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
            'action' => 'GetCustomerInfo',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/customer',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetCustomerInfoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询客户数据
     *  *
     * @param GetCustomerInfoRequest $request GetCustomerInfoRequest
     *
     * @return GetCustomerInfoResponse GetCustomerInfoResponse
     */
    public function getCustomerInfo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetCustomerInfoHeaders([]);

        return $this->getCustomerInfoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取客户洞察信息
     *  *
     * @param GetCustomerInsightRequest $request GetCustomerInsightRequest
     * @param GetCustomerInsightHeaders $headers GetCustomerInsightHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return GetCustomerInsightResponse GetCustomerInsightResponse
     */
    public function getCustomerInsightWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->customerId)) {
            $query['customerId'] = $request->customerId;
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
            'action' => 'GetCustomerInsight',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/customers/insights',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetCustomerInsightResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取客户洞察信息
     *  *
     * @param GetCustomerInsightRequest $request GetCustomerInsightRequest
     *
     * @return GetCustomerInsightResponse GetCustomerInsightResponse
     */
    public function getCustomerInsight($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetCustomerInsightHeaders([]);

        return $this->getCustomerInsightWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询企业看鉴 BV 设备详情
     *  *
     * @param GetKanjianDeviceRequest $request GetKanjianDeviceRequest
     * @param GetKanjianDeviceHeaders $headers GetKanjianDeviceHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return GetKanjianDeviceResponse GetKanjianDeviceResponse
     */
    public function getKanjianDeviceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->deviceSn)) {
            $query['deviceSn'] = $request->deviceSn;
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
            'action' => 'GetKanjianDevice',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/devices/detail',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetKanjianDeviceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询企业看鉴 BV 设备详情
     *  *
     * @param GetKanjianDeviceRequest $request GetKanjianDeviceRequest
     *
     * @return GetKanjianDeviceResponse GetKanjianDeviceResponse
     */
    public function getKanjianDevice($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetKanjianDeviceHeaders([]);

        return $this->getKanjianDeviceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询看鉴记录详情
     *  *
     * @param GetKanjianRecordRequest $request GetKanjianRecordRequest
     * @param GetKanjianRecordHeaders $headers GetKanjianRecordHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return GetKanjianRecordResponse GetKanjianRecordResponse
     */
    public function getKanjianRecordWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->recordId)) {
            $query['recordId'] = $request->recordId;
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
            'action' => 'GetKanjianRecord',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/records/detail',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetKanjianRecordResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询看鉴记录详情
     *  *
     * @param GetKanjianRecordRequest $request GetKanjianRecordRequest
     *
     * @return GetKanjianRecordResponse GetKanjianRecordResponse
     */
    public function getKanjianRecord($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetKanjianRecordHeaders([]);

        return $this->getKanjianRecordWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询看鉴主任务详情及子任务列表
     *  *
     * @param GetKanjianTaskRequest $request GetKanjianTaskRequest
     * @param GetKanjianTaskHeaders $headers GetKanjianTaskHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return GetKanjianTaskResponse GetKanjianTaskResponse
     */
    public function getKanjianTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->taskId)) {
            $query['taskId'] = $request->taskId;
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
            'action' => 'GetKanjianTask',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/tasks/detail',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetKanjianTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询看鉴主任务详情及子任务列表
     *  *
     * @param GetKanjianTaskRequest $request GetKanjianTaskRequest
     *
     * @return GetKanjianTaskResponse GetKanjianTaskResponse
     */
    public function getKanjianTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetKanjianTaskHeaders([]);

        return $this->getKanjianTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取录制计划
     *  *
     * @param string                      $taskId
     * @param GetRecordingScheduleRequest $request GetRecordingScheduleRequest
     * @param GetRecordingScheduleHeaders $headers GetRecordingScheduleHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return GetRecordingScheduleResponse GetRecordingScheduleResponse
     */
    public function getRecordingScheduleWithOptions($taskId, $request, $headers, $runtime)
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
            'action' => 'GetRecordingSchedule',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices/recording/schedules/' . $taskId . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetRecordingScheduleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取录制计划
     *  *
     * @param string                      $taskId
     * @param GetRecordingScheduleRequest $request GetRecordingScheduleRequest
     *
     * @return GetRecordingScheduleResponse GetRecordingScheduleResponse
     */
    public function getRecordingSchedule($taskId, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetRecordingScheduleHeaders([]);

        return $this->getRecordingScheduleWithOptions($taskId, $request, $headers, $runtime);
    }

    /**
     * @summary 获取服务章节摘要
     *  *
     * @param GetServiceChapterSummaryRequest $request GetServiceChapterSummaryRequest
     * @param GetServiceChapterSummaryHeaders $headers GetServiceChapterSummaryHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return GetServiceChapterSummaryResponse GetServiceChapterSummaryResponse
     */
    public function getServiceChapterSummaryWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->recordId)) {
            $query['recordId'] = $request->recordId;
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
            'action' => 'GetServiceChapterSummary',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service/chapters/summary',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetServiceChapterSummaryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取服务章节摘要
     *  *
     * @param GetServiceChapterSummaryRequest $request GetServiceChapterSummaryRequest
     *
     * @return GetServiceChapterSummaryResponse GetServiceChapterSummaryResponse
     */
    public function getServiceChapterSummary($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetServiceChapterSummaryHeaders([]);

        return $this->getServiceChapterSummaryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取服务会话总结
     *  *
     * @param GetServiceChatSummaryRequest $request GetServiceChatSummaryRequest
     * @param GetServiceChatSummaryHeaders $headers GetServiceChatSummaryHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return GetServiceChatSummaryResponse GetServiceChatSummaryResponse
     */
    public function getServiceChatSummaryWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->recordId)) {
            $query['recordId'] = $request->recordId;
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
            'action' => 'GetServiceChatSummary',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service/chats/summary',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetServiceChatSummaryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取服务会话总结
     *  *
     * @param GetServiceChatSummaryRequest $request GetServiceChatSummaryRequest
     *
     * @return GetServiceChatSummaryResponse GetServiceChatSummaryResponse
     */
    public function getServiceChatSummary($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetServiceChatSummaryHeaders([]);

        return $this->getServiceChatSummaryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询服务质检信息
     *  *
     * @param GetServiceQualityInspectionRequest $request GetServiceQualityInspectionRequest
     * @param GetServiceQualityInspectionHeaders $headers GetServiceQualityInspectionHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return GetServiceQualityInspectionResponse GetServiceQualityInspectionResponse
     */
    public function getServiceQualityInspectionWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->recordId)) {
            $query['recordId'] = $request->recordId;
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
            'action' => 'GetServiceQualityInspection',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service/quality-inspections',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetServiceQualityInspectionResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询服务质检信息
     *  *
     * @param GetServiceQualityInspectionRequest $request GetServiceQualityInspectionRequest
     *
     * @return GetServiceQualityInspectionResponse GetServiceQualityInspectionResponse
     */
    public function getServiceQualityInspection($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetServiceQualityInspectionHeaders([]);

        return $this->getServiceQualityInspectionWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取单条服务记录
     *  *
     * @param GetServiceRecordRequest $request GetServiceRecordRequest
     * @param GetServiceRecordHeaders $headers GetServiceRecordHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return GetServiceRecordResponse GetServiceRecordResponse
     */
    public function getServiceRecordWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->id)) {
            $query['id'] = $request->id;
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
            'action' => 'GetServiceRecord',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service-record',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetServiceRecordResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取单条服务记录
     *  *
     * @param GetServiceRecordRequest $request GetServiceRecordRequest
     *
     * @return GetServiceRecordResponse GetServiceRecordResponse
     */
    public function getServiceRecord($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetServiceRecordHeaders([]);

        return $this->getServiceRecordWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取服务记录音频转写信息
     *  *
     * @param GetServiceRecordTranscriptRequest $request GetServiceRecordTranscriptRequest
     * @param GetServiceRecordTranscriptHeaders $headers GetServiceRecordTranscriptHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return GetServiceRecordTranscriptResponse GetServiceRecordTranscriptResponse
     */
    public function getServiceRecordTranscriptWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->id)) {
            $query['id'] = $request->id;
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
            'action' => 'GetServiceRecordTranscript',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service/transcript',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetServiceRecordTranscriptResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取服务记录音频转写信息
     *  *
     * @param GetServiceRecordTranscriptRequest $request GetServiceRecordTranscriptRequest
     *
     * @return GetServiceRecordTranscriptResponse GetServiceRecordTranscriptResponse
     */
    public function getServiceRecordTranscript($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetServiceRecordTranscriptHeaders([]);

        return $this->getServiceRecordTranscriptWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取分析方案配置
     *  *
     * @param GetSolutionConfigRequest $request GetSolutionConfigRequest
     * @param GetSolutionConfigHeaders $headers GetSolutionConfigHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return GetSolutionConfigResponse GetSolutionConfigResponse
     */
    public function getSolutionConfigWithOptions($request, $headers, $runtime)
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
            'action' => 'GetSolutionConfig',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/solutions/configurations',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetSolutionConfigResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取分析方案配置
     *  *
     * @param GetSolutionConfigRequest $request GetSolutionConfigRequest
     *
     * @return GetSolutionConfigResponse GetSolutionConfigResponse
     */
    public function getSolutionConfig($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetSolutionConfigHeaders([]);

        return $this->getSolutionConfigWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 获取团队信息
     *  *
     * @param string         $teamCode
     * @param GetTeamRequest $request  GetTeamRequest
     * @param GetTeamHeaders $headers  GetTeamHeaders
     * @param RuntimeOptions $runtime  runtime options for this request RuntimeOptions
     *
     * @return GetTeamResponse GetTeamResponse
     */
    public function getTeamWithOptions($teamCode, $request, $headers, $runtime)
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
            'action' => 'GetTeam',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/teams/' . $teamCode . '',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取团队信息
     *  *
     * @param string         $teamCode
     * @param GetTeamRequest $request  GetTeamRequest
     *
     * @return GetTeamResponse GetTeamResponse
     */
    public function getTeam($teamCode, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetTeamHeaders([]);

        return $this->getTeamWithOptions($teamCode, $request, $headers, $runtime);
    }

    /**
     * @summary 查询团队成员
     *  *
     * @param string               $teamCode
     * @param GetTeamMemberRequest $request  GetTeamMemberRequest
     * @param GetTeamMemberHeaders $headers  GetTeamMemberHeaders
     * @param RuntimeOptions       $runtime  runtime options for this request RuntimeOptions
     *
     * @return GetTeamMemberResponse GetTeamMemberResponse
     */
    public function getTeamMemberWithOptions($teamCode, $request, $headers, $runtime)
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
            'action' => 'GetTeamMember',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/teams/' . $teamCode . '/members',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetTeamMemberResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询团队成员
     *  *
     * @param string               $teamCode
     * @param GetTeamMemberRequest $request  GetTeamMemberRequest
     *
     * @return GetTeamMemberResponse GetTeamMemberResponse
     */
    public function getTeamMember($teamCode, $request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetTeamMemberHeaders([]);

        return $this->getTeamMemberWithOptions($teamCode, $request, $headers, $runtime);
    }

    /**
     * @summary 获取文件转写的概要信息
     *  *
     * @param GetTranscriptSummaryRequest $request GetTranscriptSummaryRequest
     * @param GetTranscriptSummaryHeaders $headers GetTranscriptSummaryHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return GetTranscriptSummaryResponse GetTranscriptSummaryResponse
     */
    public function getTranscriptSummaryWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->deviceType)) {
            $query['deviceType'] = $request->deviceType;
        }
        if (!Utils::isUnset($request->fileId)) {
            $query['fileId'] = $request->fileId;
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
            'action' => 'GetTranscriptSummary',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/transcripts/summary',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return GetTranscriptSummaryResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 获取文件转写的概要信息
     *  *
     * @param GetTranscriptSummaryRequest $request GetTranscriptSummaryRequest
     *
     * @return GetTranscriptSummaryResponse GetTranscriptSummaryResponse
     */
    public function getTranscriptSummary($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new GetTranscriptSummaryHeaders([]);

        return $this->getTranscriptSummaryWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询 A1 系列企业设备列表
     *  *
     * @param ListA1DeviceRequest $request ListA1DeviceRequest
     * @param ListA1DeviceHeaders $headers ListA1DeviceHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return ListA1DeviceResponse ListA1DeviceResponse
     */
    public function listA1DeviceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->maxResults)) {
            $body['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $body['nextToken'] = $request->nextToken;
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
            'action' => 'ListA1Device',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/a1/devices/list',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListA1DeviceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询 A1 系列企业设备列表
     *  *
     * @param ListA1DeviceRequest $request ListA1DeviceRequest
     *
     * @return ListA1DeviceResponse ListA1DeviceResponse
     */
    public function listA1Device($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListA1DeviceHeaders([]);

        return $this->listA1DeviceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询指定绑定人在授权企业中的 A1、A2 企业版设备
     *  *
     * @param ListA1IndustryUserDevicesRequest $request ListA1IndustryUserDevicesRequest
     * @param ListA1IndustryUserDevicesHeaders $headers ListA1IndustryUserDevicesHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return ListA1IndustryUserDevicesResponse ListA1IndustryUserDevicesResponse
     */
    public function listA1IndustryUserDevicesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->maxResults)) {
            $body['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $body['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->unionId)) {
            $body['unionId'] = $request->unionId;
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
            'action' => 'ListA1IndustryUserDevices',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/a1/industry/users/devices/query',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListA1IndustryUserDevicesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询指定绑定人在授权企业中的 A1、A2 企业版设备
     *  *
     * @param ListA1IndustryUserDevicesRequest $request ListA1IndustryUserDevicesRequest
     *
     * @return ListA1IndustryUserDevicesResponse ListA1IndustryUserDevicesResponse
     */
    public function listA1IndustryUserDevices($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListA1IndustryUserDevicesHeaders([]);

        return $this->listA1IndustryUserDevicesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询客户列表
     *  *
     * @param ListCustomerRequest $request ListCustomerRequest
     * @param ListCustomerHeaders $headers ListCustomerHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return ListCustomerResponse ListCustomerResponse
     */
    public function listCustomerWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->endTime)) {
            $query['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->ownerUserId)) {
            $query['ownerUserId'] = $request->ownerUserId;
        }
        if (!Utils::isUnset($request->startTime)) {
            $query['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $query['teamCode'] = $request->teamCode;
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
            'action' => 'ListCustomer',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/customers',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListCustomerResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询客户列表
     *  *
     * @param ListCustomerRequest $request ListCustomerRequest
     *
     * @return ListCustomerResponse ListCustomerResponse
     */
    public function listCustomer($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListCustomerHeaders([]);

        return $this->listCustomerWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询设备列表
     *  *
     * @param ListDeviceRequest $request ListDeviceRequest
     * @param ListDeviceHeaders $headers ListDeviceHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return ListDeviceResponse ListDeviceResponse
     */
    public function listDeviceWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->sn)) {
            $query['sn'] = $request->sn;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $query['teamCode'] = $request->teamCode;
        }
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
            'action' => 'ListDevice',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListDeviceResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询设备列表
     *  *
     * @param ListDeviceRequest $request ListDeviceRequest
     *
     * @return ListDeviceResponse ListDeviceResponse
     */
    public function listDevice($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListDeviceHeaders([]);

        return $this->listDeviceWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询设备录音时长
     *  *
     * @param ListDeviceRecordingDurationRequest $request ListDeviceRecordingDurationRequest
     * @param ListDeviceRecordingDurationHeaders $headers ListDeviceRecordingDurationHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return ListDeviceRecordingDurationResponse ListDeviceRecordingDurationResponse
     */
    public function listDeviceRecordingDurationWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->endTime)) {
            $query['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->sn)) {
            $query['sn'] = $request->sn;
        }
        if (!Utils::isUnset($request->startTime)) {
            $query['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $query['teamCode'] = $request->teamCode;
        }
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
            'action' => 'ListDeviceRecordingDuration',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices/recording-durations',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListDeviceRecordingDurationResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询设备录音时长
     *  *
     * @param ListDeviceRecordingDurationRequest $request ListDeviceRecordingDurationRequest
     *
     * @return ListDeviceRecordingDurationResponse ListDeviceRecordingDurationResponse
     */
    public function listDeviceRecordingDuration($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListDeviceRecordingDurationHeaders([]);

        return $this->listDeviceRecordingDurationWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询看鉴 BV 设备列表
     *  *
     * @param ListKanjianDevicesRequest $request ListKanjianDevicesRequest
     * @param ListKanjianDevicesHeaders $headers ListKanjianDevicesHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return ListKanjianDevicesResponse ListKanjianDevicesResponse
     */
    public function listKanjianDevicesWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->cursor)) {
            $query['cursor'] = $request->cursor;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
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
            'action' => 'ListKanjianDevices',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/devices',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListKanjianDevicesResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询看鉴 BV 设备列表
     *  *
     * @param ListKanjianDevicesRequest $request ListKanjianDevicesRequest
     *
     * @return ListKanjianDevicesResponse ListKanjianDevicesResponse
     */
    public function listKanjianDevices($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListKanjianDevicesHeaders([]);

        return $this->listKanjianDevicesWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询看鉴记录列表
     *  *
     * @param ListKanjianRecordsRequest $request ListKanjianRecordsRequest
     * @param ListKanjianRecordsHeaders $headers ListKanjianRecordsHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return ListKanjianRecordsResponse ListKanjianRecordsResponse
     */
    public function listKanjianRecordsWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->cursor)) {
            $query['cursor'] = $request->cursor;
        }
        if (!Utils::isUnset($request->deviceSn)) {
            $query['deviceSn'] = $request->deviceSn;
        }
        if (!Utils::isUnset($request->endTime)) {
            $query['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->mainTaskId)) {
            $query['mainTaskId'] = $request->mainTaskId;
        }
        if (!Utils::isUnset($request->operatorUserId)) {
            $query['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->source)) {
            $query['source'] = $request->source;
        }
        if (!Utils::isUnset($request->startTime)) {
            $query['startTime'] = $request->startTime;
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
            'action' => 'ListKanjianRecords',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/records',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListKanjianRecordsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询看鉴记录列表
     *  *
     * @param ListKanjianRecordsRequest $request ListKanjianRecordsRequest
     *
     * @return ListKanjianRecordsResponse ListKanjianRecordsResponse
     */
    public function listKanjianRecords($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListKanjianRecordsHeaders([]);

        return $this->listKanjianRecordsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询看鉴任务列表
     *  *
     * @param ListKanjianTasksRequest $request ListKanjianTasksRequest
     * @param ListKanjianTasksHeaders $headers ListKanjianTasksHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return ListKanjianTasksResponse ListKanjianTasksResponse
     */
    public function listKanjianTasksWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->cursor)) {
            $query['cursor'] = $request->cursor;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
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
            'action' => 'ListKanjianTasks',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/tasks',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListKanjianTasksResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询看鉴任务列表
     *  *
     * @param ListKanjianTasksRequest $request ListKanjianTasksRequest
     *
     * @return ListKanjianTasksResponse ListKanjianTasksResponse
     */
    public function listKanjianTasks($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListKanjianTasksHeaders([]);

        return $this->listKanjianTasksWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询服务记录
     *  *
     * @param ListServiceRecordRequest $request ListServiceRecordRequest
     * @param ListServiceRecordHeaders $headers ListServiceRecordHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return ListServiceRecordResponse ListServiceRecordResponse
     */
    public function listServiceRecordWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->customerId)) {
            $query['customerId'] = $request->customerId;
        }
        if (!Utils::isUnset($request->endTime)) {
            $query['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->orderNo)) {
            $query['orderNo'] = $request->orderNo;
        }
        if (!Utils::isUnset($request->startTime)) {
            $query['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $query['teamCode'] = $request->teamCode;
        }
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
            'action' => 'ListServiceRecord',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service-records',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListServiceRecordResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询服务记录
     *  *
     * @param ListServiceRecordRequest $request ListServiceRecordRequest
     *
     * @return ListServiceRecordResponse ListServiceRecordResponse
     */
    public function listServiceRecord($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListServiceRecordHeaders([]);

        return $this->listServiceRecordWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询服务记录待办列表
     *  *
     * @param ListServiceTodoRequest $request ListServiceTodoRequest
     * @param ListServiceTodoHeaders $headers ListServiceTodoHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return ListServiceTodoResponse ListServiceTodoResponse
     */
    public function listServiceTodoWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->recordId)) {
            $query['recordId'] = $request->recordId;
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
            'action' => 'ListServiceTodo',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service-todos',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListServiceTodoResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询服务记录待办列表
     *  *
     * @param ListServiceTodoRequest $request ListServiceTodoRequest
     *
     * @return ListServiceTodoResponse ListServiceTodoResponse
     */
    public function listServiceTodo($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListServiceTodoHeaders([]);

        return $this->listServiceTodoWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询团队列表
     *  *
     * @param ListTeamRequest $request ListTeamRequest
     * @param ListTeamHeaders $headers ListTeamHeaders
     * @param RuntimeOptions  $runtime runtime options for this request RuntimeOptions
     *
     * @return ListTeamResponse ListTeamResponse
     */
    public function listTeamWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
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
            'action' => 'ListTeam',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/teams',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ListTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询团队列表
     *  *
     * @param ListTeamRequest $request ListTeamRequest
     *
     * @return ListTeamResponse ListTeamResponse
     */
    public function listTeam($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ListTeamHeaders([]);

        return $this->listTeamWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 团队成员管理
     *  *
     * @param ManageTeamMemberRequest $request ManageTeamMemberRequest
     * @param ManageTeamMemberHeaders $headers ManageTeamMemberHeaders
     * @param RuntimeOptions          $runtime runtime options for this request RuntimeOptions
     *
     * @return ManageTeamMemberResponse ManageTeamMemberResponse
     */
    public function manageTeamMemberWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->addMembers)) {
            $body['addMembers'] = $request->addMembers;
        }
        if (!Utils::isUnset($request->removeMembers)) {
            $body['removeMembers'] = $request->removeMembers;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $body['teamCode'] = $request->teamCode;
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
            'action' => 'ManageTeamMember',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/teams/members',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return ManageTeamMemberResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 团队成员管理
     *  *
     * @param ManageTeamMemberRequest $request ManageTeamMemberRequest
     *
     * @return ManageTeamMemberResponse ManageTeamMemberResponse
     */
    public function manageTeamMember($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new ManageTeamMemberHeaders([]);

        return $this->manageTeamMemberWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页拉取看鉴记录的关键识别结果
     *  *
     * @param PageKanjianRecordAnalysisRequest $request PageKanjianRecordAnalysisRequest
     * @param PageKanjianRecordAnalysisHeaders $headers PageKanjianRecordAnalysisHeaders
     * @param RuntimeOptions                   $runtime runtime options for this request RuntimeOptions
     *
     * @return PageKanjianRecordAnalysisResponse PageKanjianRecordAnalysisResponse
     */
    public function pageKanjianRecordAnalysisWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->cursor)) {
            $query['cursor'] = $request->cursor;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->recordId)) {
            $query['recordId'] = $request->recordId;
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
            'action' => 'PageKanjianRecordAnalysis',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/records/analysis',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return PageKanjianRecordAnalysisResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页拉取看鉴记录的关键识别结果
     *  *
     * @param PageKanjianRecordAnalysisRequest $request PageKanjianRecordAnalysisRequest
     *
     * @return PageKanjianRecordAnalysisResponse PageKanjianRecordAnalysisResponse
     */
    public function pageKanjianRecordAnalysis($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new PageKanjianRecordAnalysisHeaders([]);

        return $this->pageKanjianRecordAnalysisWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页拉取看鉴记录的过程记录结果
     *  *
     * @param PageKanjianRecordProcessRequest $request PageKanjianRecordProcessRequest
     * @param PageKanjianRecordProcessHeaders $headers PageKanjianRecordProcessHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return PageKanjianRecordProcessResponse PageKanjianRecordProcessResponse
     */
    public function pageKanjianRecordProcessWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->cursor)) {
            $query['cursor'] = $request->cursor;
        }
        if (!Utils::isUnset($request->pageSize)) {
            $query['pageSize'] = $request->pageSize;
        }
        if (!Utils::isUnset($request->recordId)) {
            $query['recordId'] = $request->recordId;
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
            'action' => 'PageKanjianRecordProcess',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/records/process',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return PageKanjianRecordProcessResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页拉取看鉴记录的过程记录结果
     *  *
     * @param PageKanjianRecordProcessRequest $request PageKanjianRecordProcessRequest
     *
     * @return PageKanjianRecordProcessResponse PageKanjianRecordProcessResponse
     */
    public function pageKanjianRecordProcess($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new PageKanjianRecordProcessHeaders([]);

        return $this->pageKanjianRecordProcessWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询asr结果
     *  *
     * @param QueryAsrTaskRequest $request QueryAsrTaskRequest
     * @param QueryAsrTaskHeaders $headers QueryAsrTaskHeaders
     * @param RuntimeOptions      $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryAsrTaskResponse QueryAsrTaskResponse
     */
    public function queryAsrTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->taskId)) {
            $query['taskId'] = $request->taskId;
        }
        if (!Utils::isUnset($request->unionId)) {
            $query['unionId'] = $request->unionId;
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
            'action' => 'QueryAsrTask',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/asr/query',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryAsrTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询asr结果
     *  *
     * @param QueryAsrTaskRequest $request QueryAsrTaskRequest
     *
     * @return QueryAsrTaskResponse QueryAsrTaskResponse
     */
    public function queryAsrTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryAsrTaskHeaders([]);

        return $this->queryAsrTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询指定设备的音频文件列表
     *  *
     * @param QueryAudioFileRequest $request QueryAudioFileRequest
     * @param QueryAudioFileHeaders $headers QueryAudioFileHeaders
     * @param RuntimeOptions        $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryAudioFileResponse QueryAudioFileResponse
     */
    public function queryAudioFileWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deviceType)) {
            $body['deviceType'] = $request->deviceType;
        }
        if (!Utils::isUnset($request->endTimestamp)) {
            $body['endTimestamp'] = $request->endTimestamp;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $body['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $body['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->sn)) {
            $body['sn'] = $request->sn;
        }
        if (!Utils::isUnset($request->startTimestamp)) {
            $body['startTimestamp'] = $request->startTimestamp;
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
            'action' => 'QueryAudioFile',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/device/audio/list',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryAudioFileResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询指定设备的音频文件列表
     *  *
     * @param QueryAudioFileRequest $request QueryAudioFileRequest
     *
     * @return QueryAudioFileResponse QueryAudioFileResponse
     */
    public function queryAudioFile($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryAudioFileHeaders([]);

        return $this->queryAudioFileWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量获取设备详情
     *  *
     * @param QueryDeviceDetailRequest $request QueryDeviceDetailRequest
     * @param QueryDeviceDetailHeaders $headers QueryDeviceDetailHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryDeviceDetailResponse QueryDeviceDetailResponse
     */
    public function queryDeviceDetailWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deviceType)) {
            $body['deviceType'] = $request->deviceType;
        }
        if (!Utils::isUnset($request->snList)) {
            $body['snList'] = $request->snList;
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
            'action' => 'QueryDeviceDetail',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/device/list',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryDeviceDetailResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量获取设备详情
     *  *
     * @param QueryDeviceDetailRequest $request QueryDeviceDetailRequest
     *
     * @return QueryDeviceDetailResponse QueryDeviceDetailResponse
     */
    public function queryDeviceDetail($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryDeviceDetailHeaders([]);

        return $this->queryDeviceDetailWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询设备属性
     *  *
     * @param QueryDeviceStatusRequest $request QueryDeviceStatusRequest
     * @param QueryDeviceStatusHeaders $headers QueryDeviceStatusHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryDeviceStatusResponse QueryDeviceStatusResponse
     */
    public function queryDeviceStatusWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deviceType)) {
            $body['deviceType'] = $request->deviceType;
        }
        if (!Utils::isUnset($request->snList)) {
            $body['snList'] = $request->snList;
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
            'action' => 'QueryDeviceStatus',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/device/status',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryDeviceStatusResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询设备属性
     *  *
     * @param QueryDeviceStatusRequest $request QueryDeviceStatusRequest
     *
     * @return QueryDeviceStatusResponse QueryDeviceStatusResponse
     */
    public function queryDeviceStatus($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryDeviceStatusHeaders([]);

        return $this->queryDeviceStatusWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据听记ID获取A1音频文件信息
     *  *
     * @param QueryFileInfoByMinutesIdRequest $request QueryFileInfoByMinutesIdRequest
     * @param QueryFileInfoByMinutesIdHeaders $headers QueryFileInfoByMinutesIdHeaders
     * @param RuntimeOptions                  $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryFileInfoByMinutesIdResponse QueryFileInfoByMinutesIdResponse
     */
    public function queryFileInfoByMinutesIdWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->minutesId)) {
            $query['minutesId'] = $request->minutesId;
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
            'action' => 'QueryFileInfoByMinutesId',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/audios/minutes',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryFileInfoByMinutesIdResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据听记ID获取A1音频文件信息
     *  *
     * @param QueryFileInfoByMinutesIdRequest $request QueryFileInfoByMinutesIdRequest
     *
     * @return QueryFileInfoByMinutesIdResponse QueryFileInfoByMinutesIdResponse
     */
    public function queryFileInfoByMinutesId($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryFileInfoByMinutesIdHeaders([]);

        return $this->queryFileInfoByMinutesIdWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询指定设备的完整原始录音文件
     *  *
     * @param QueryRawAudioFileRequest $request QueryRawAudioFileRequest
     * @param QueryRawAudioFileHeaders $headers QueryRawAudioFileHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryRawAudioFileResponse QueryRawAudioFileResponse
     */
    public function queryRawAudioFileWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->endTimestamp)) {
            $query['endTimestamp'] = $request->endTimestamp;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->sn)) {
            $query['sn'] = $request->sn;
        }
        if (!Utils::isUnset($request->startTimestamp)) {
            $query['startTimestamp'] = $request->startTimestamp;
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
            'action' => 'QueryRawAudioFile',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/audio/raw/files',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryRawAudioFileResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询指定设备的完整原始录音文件
     *  *
     * @param QueryRawAudioFileRequest $request QueryRawAudioFileRequest
     *
     * @return QueryRawAudioFileResponse QueryRawAudioFileResponse
     */
    public function queryRawAudioFile($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryRawAudioFileHeaders([]);

        return $this->queryRawAudioFileWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询销售洞察数据
     *  *
     * @param QuerySalesInsightsRequest $tmpReq  QuerySalesInsightsRequest
     * @param QuerySalesInsightsHeaders $headers QuerySalesInsightsHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return QuerySalesInsightsResponse QuerySalesInsightsResponse
     */
    public function querySalesInsightsWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new QuerySalesInsightsShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->userIdList)) {
            $request->userIdListShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->userIdList, 'userIdList', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->analysisDate)) {
            $query['analysisDate'] = $request->analysisDate;
        }
        if (!Utils::isUnset($request->userIdListShrink)) {
            $query['userIdList'] = $request->userIdListShrink;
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
            'action' => 'QuerySalesInsights',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/sales/insights',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QuerySalesInsightsResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询销售洞察数据
     *  *
     * @param QuerySalesInsightsRequest $request QuerySalesInsightsRequest
     *
     * @return QuerySalesInsightsResponse QuerySalesInsightsResponse
     */
    public function querySalesInsights($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QuerySalesInsightsHeaders([]);

        return $this->querySalesInsightsWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 查询服务记录定位信息
     *  *
     * @param QueryServiceRecordLocationRequest $tmpReq  QueryServiceRecordLocationRequest
     * @param QueryServiceRecordLocationHeaders $headers QueryServiceRecordLocationHeaders
     * @param RuntimeOptions                    $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryServiceRecordLocationResponse QueryServiceRecordLocationResponse
     */
    public function queryServiceRecordLocationWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new QueryServiceRecordLocationShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->recordIdList)) {
            $request->recordIdListShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->recordIdList, 'recordIdList', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->locationAmountLimit)) {
            $query['locationAmountLimit'] = $request->locationAmountLimit;
        }
        if (!Utils::isUnset($request->recordIdListShrink)) {
            $query['recordIdList'] = $request->recordIdListShrink;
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
            'action' => 'QueryServiceRecordLocation',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service-record/location',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryServiceRecordLocationResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 查询服务记录定位信息
     *  *
     * @param QueryServiceRecordLocationRequest $request QueryServiceRecordLocationRequest
     *
     * @return QueryServiceRecordLocationResponse QueryServiceRecordLocationResponse
     */
    public function queryServiceRecordLocation($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryServiceRecordLocationHeaders([]);

        return $this->queryServiceRecordLocationWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 分页查询员工统计数据
     *  *
     * @param QueryStaffStatisticDataRequest $request QueryStaffStatisticDataRequest
     * @param QueryStaffStatisticDataHeaders $headers QueryStaffStatisticDataHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryStaffStatisticDataResponse QueryStaffStatisticDataResponse
     */
    public function queryStaffStatisticDataWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->day)) {
            $query['day'] = $request->day;
        }
        if (!Utils::isUnset($request->maxResults)) {
            $query['maxResults'] = $request->maxResults;
        }
        if (!Utils::isUnset($request->nextToken)) {
            $query['nextToken'] = $request->nextToken;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $query['teamCode'] = $request->teamCode;
        }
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
            'action' => 'QueryStaffStatisticData',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/data/staff',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryStaffStatisticDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 分页查询员工统计数据
     *  *
     * @param QueryStaffStatisticDataRequest $request QueryStaffStatisticDataRequest
     *
     * @return QueryStaffStatisticDataResponse QueryStaffStatisticDataResponse
     */
    public function queryStaffStatisticData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryStaffStatisticDataHeaders([]);

        return $this->queryStaffStatisticDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量查询用户绑定设备位置的信息
     *  *
     * @param QueryUserBindDeviceLocationRequest $tmpReq  QueryUserBindDeviceLocationRequest
     * @param QueryUserBindDeviceLocationHeaders $headers QueryUserBindDeviceLocationHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryUserBindDeviceLocationResponse QueryUserBindDeviceLocationResponse
     */
    public function queryUserBindDeviceLocationWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new QueryUserBindDeviceLocationShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->userIdList)) {
            $request->userIdListShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->userIdList, 'userIdList', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->userIdListShrink)) {
            $query['userIdList'] = $request->userIdListShrink;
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
            'action' => 'QueryUserBindDeviceLocation',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/user/location',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryUserBindDeviceLocationResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量查询用户绑定设备位置的信息
     *  *
     * @param QueryUserBindDeviceLocationRequest $request QueryUserBindDeviceLocationRequest
     *
     * @return QueryUserBindDeviceLocationResponse QueryUserBindDeviceLocationResponse
     */
    public function queryUserBindDeviceLocation($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryUserBindDeviceLocationHeaders([]);

        return $this->queryUserBindDeviceLocationWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 根据员工 userId 查询其当前绑定设备在指定时间范围内的位置（轨迹）信息
     *  *
     * @param QueryUserDeviceLocationRequest $request QueryUserDeviceLocationRequest
     * @param QueryUserDeviceLocationHeaders $headers QueryUserDeviceLocationHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return QueryUserDeviceLocationResponse QueryUserDeviceLocationResponse
     */
    public function queryUserDeviceLocationWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->endTime)) {
            $query['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->sn)) {
            $query['sn'] = $request->sn;
        }
        if (!Utils::isUnset($request->startTime)) {
            $query['startTime'] = $request->startTime;
        }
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
            'action' => 'QueryUserDeviceLocation',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/device/queryUserDeviceLocation',
            'method' => 'GET',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return QueryUserDeviceLocationResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 根据员工 userId 查询其当前绑定设备在指定时间范围内的位置（轨迹）信息
     *  *
     * @param QueryUserDeviceLocationRequest $request QueryUserDeviceLocationRequest
     *
     * @return QueryUserDeviceLocationResponse QueryUserDeviceLocationResponse
     */
    public function queryUserDeviceLocation($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new QueryUserDeviceLocationHeaders([]);

        return $this->queryUserDeviceLocationWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary BV 设备开始录制
     *  *
     * @param StartKanjianRecordingRequest $request StartKanjianRecordingRequest
     * @param StartKanjianRecordingHeaders $headers StartKanjianRecordingHeaders
     * @param RuntimeOptions               $runtime runtime options for this request RuntimeOptions
     *
     * @return StartKanjianRecordingResponse StartKanjianRecordingResponse
     */
    public function startKanjianRecordingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->deviceSn)) {
            $body['deviceSn'] = $request->deviceSn;
        }
        if (!Utils::isUnset($request->mainTaskId)) {
            $body['mainTaskId'] = $request->mainTaskId;
        }
        if (!Utils::isUnset($request->operatorUserId)) {
            $body['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->title)) {
            $body['title'] = $request->title;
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
            'action' => 'StartKanjianRecording',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/recordings/start',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return StartKanjianRecordingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary BV 设备开始录制
     *  *
     * @param StartKanjianRecordingRequest $request StartKanjianRecordingRequest
     *
     * @return StartKanjianRecordingResponse StartKanjianRecordingResponse
     */
    public function startKanjianRecording($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new StartKanjianRecordingHeaders([]);

        return $this->startKanjianRecordingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary BV 设备结束录制
     *  *
     * @param StopKanjianRecordingRequest $request StopKanjianRecordingRequest
     * @param StopKanjianRecordingHeaders $headers StopKanjianRecordingHeaders
     * @param RuntimeOptions              $runtime runtime options for this request RuntimeOptions
     *
     * @return StopKanjianRecordingResponse StopKanjianRecordingResponse
     */
    public function stopKanjianRecordingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->operatorUserId)) {
            $body['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->sessionId)) {
            $body['sessionId'] = $request->sessionId;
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
            'action' => 'StopKanjianRecording',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/recordings/stop',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return StopKanjianRecordingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary BV 设备结束录制
     *  *
     * @param StopKanjianRecordingRequest $request StopKanjianRecordingRequest
     *
     * @return StopKanjianRecordingResponse StopKanjianRecordingResponse
     */
    public function stopKanjianRecording($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new StopKanjianRecordingHeaders([]);

        return $this->stopKanjianRecordingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 提交agent异步任务
     *  *
     * @param SubmitAgentTaskRequest $request SubmitAgentTaskRequest
     * @param SubmitAgentTaskHeaders $headers SubmitAgentTaskHeaders
     * @param RuntimeOptions         $runtime runtime options for this request RuntimeOptions
     *
     * @return SubmitAgentTaskResponse SubmitAgentTaskResponse
     */
    public function submitAgentTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $query = [];
        if (!Utils::isUnset($request->agentCode)) {
            $query['agentCode'] = $request->agentCode;
        }
        if (!Utils::isUnset($request->bizIdentify)) {
            $query['bizIdentify'] = $request->bizIdentify;
        }
        if (!Utils::isUnset($request->input)) {
            $query['input'] = $request->input;
        }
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
            'action' => 'SubmitAgentTask',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/agenttask/submit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SubmitAgentTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 提交agent异步任务
     *  *
     * @param SubmitAgentTaskRequest $request SubmitAgentTaskRequest
     *
     * @return SubmitAgentTaskResponse SubmitAgentTaskResponse
     */
    public function submitAgentTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SubmitAgentTaskHeaders([]);

        return $this->submitAgentTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary asr离线任务
     *  *
     * @param SubmitAsrTaskRequest $request SubmitAsrTaskRequest
     * @param SubmitAsrTaskHeaders $headers SubmitAsrTaskHeaders
     * @param RuntimeOptions       $runtime runtime options for this request RuntimeOptions
     *
     * @return SubmitAsrTaskResponse SubmitAsrTaskResponse
     */
    public function submitAsrTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizKey)) {
            $body['bizKey'] = $request->bizKey;
        }
        if (!Utils::isUnset($request->dentryId)) {
            $body['dentryId'] = $request->dentryId;
        }
        if (!Utils::isUnset($request->phrases)) {
            $body['phrases'] = $request->phrases;
        }
        if (!Utils::isUnset($request->sourceLanguage)) {
            $body['sourceLanguage'] = $request->sourceLanguage;
        }
        if (!Utils::isUnset($request->spaceId)) {
            $body['spaceId'] = $request->spaceId;
        }
        if (!Utils::isUnset($request->transcription)) {
            $body['transcription'] = $request->transcription;
        }
        if (!Utils::isUnset($request->unionId)) {
            $body['unionId'] = $request->unionId;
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
            'action' => 'SubmitAsrTask',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/asr/create',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SubmitAsrTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary asr离线任务
     *  *
     * @param SubmitAsrTaskRequest $request SubmitAsrTaskRequest
     *
     * @return SubmitAsrTaskResponse SubmitAsrTaskResponse
     */
    public function submitAsrTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SubmitAsrTaskHeaders([]);

        return $this->submitAsrTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 提交切客数据
     *  *
     * @param SubmitCustomerSplitDataRequest $tmpReq  SubmitCustomerSplitDataRequest
     * @param SubmitCustomerSplitDataHeaders $headers SubmitCustomerSplitDataHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return SubmitCustomerSplitDataResponse SubmitCustomerSplitDataResponse
     */
    public function submitCustomerSplitDataWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new SubmitCustomerSplitDataShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->splitParams)) {
            $request->splitParamsShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->splitParams, 'splitParams', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->splitParamsShrink)) {
            $query['splitParams'] = $request->splitParamsShrink;
        }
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
            'action' => 'SubmitCustomerSplitData',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/customersplit/submit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SubmitCustomerSplitDataResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 提交切客数据
     *  *
     * @param SubmitCustomerSplitDataRequest $request SubmitCustomerSplitDataRequest
     *
     * @return SubmitCustomerSplitDataResponse SubmitCustomerSplitDataResponse
     */
    public function submitCustomerSplitData($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SubmitCustomerSplitDataHeaders([]);

        return $this->submitCustomerSplitDataWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 提交视频创建看鉴记录并触发AI分析
     *  *
     * @param SubmitKanjianRecordRequest $request SubmitKanjianRecordRequest
     * @param SubmitKanjianRecordHeaders $headers SubmitKanjianRecordHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return SubmitKanjianRecordResponse SubmitKanjianRecordResponse
     */
    public function submitKanjianRecordWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->bizId)) {
            $body['bizId'] = $request->bizId;
        }
        if (!Utils::isUnset($request->mainTaskId)) {
            $body['mainTaskId'] = $request->mainTaskId;
        }
        if (!Utils::isUnset($request->operatorUserId)) {
            $body['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
        }
        if (!Utils::isUnset($request->title)) {
            $body['title'] = $request->title;
        }
        if (!Utils::isUnset($request->videoUrl)) {
            $body['videoUrl'] = $request->videoUrl;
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
            'action' => 'SubmitKanjianRecord',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/records/submit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return SubmitKanjianRecordResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 提交视频创建看鉴记录并触发AI分析
     *  *
     * @param SubmitKanjianRecordRequest $request SubmitKanjianRecordRequest
     *
     * @return SubmitKanjianRecordResponse SubmitKanjianRecordResponse
     */
    public function submitKanjianRecord($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new SubmitKanjianRecordHeaders([]);

        return $this->submitKanjianRecordWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新设备绑定关系
     *  *
     * @param UpdateDeviceBindingRequest $request UpdateDeviceBindingRequest
     * @param UpdateDeviceBindingHeaders $headers UpdateDeviceBindingHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateDeviceBindingResponse UpdateDeviceBindingResponse
     */
    public function updateDeviceBindingWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->action)) {
            $body['action'] = $request->action;
        }
        if (!Utils::isUnset($request->sn)) {
            $body['sn'] = $request->sn;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $body['teamCode'] = $request->teamCode;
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
            'action' => 'UpdateDeviceBinding',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices/binding/update',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateDeviceBindingResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新设备绑定关系
     *  *
     * @param UpdateDeviceBindingRequest $request UpdateDeviceBindingRequest
     *
     * @return UpdateDeviceBindingResponse UpdateDeviceBindingResponse
     */
    public function updateDeviceBinding($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateDeviceBindingHeaders([]);

        return $this->updateDeviceBindingWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新看鉴主任务
     *  *
     * @param UpdateKanjianTaskRequest $request UpdateKanjianTaskRequest
     * @param UpdateKanjianTaskHeaders $headers UpdateKanjianTaskHeaders
     * @param RuntimeOptions           $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateKanjianTaskResponse UpdateKanjianTaskResponse
     */
    public function updateKanjianTaskWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->adminUserIds)) {
            $body['adminUserIds'] = $request->adminUserIds;
        }
        if (!Utils::isUnset($request->description)) {
            $body['description'] = $request->description;
        }
        if (!Utils::isUnset($request->executorUserIds)) {
            $body['executorUserIds'] = $request->executorUserIds;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->operatorUserId)) {
            $body['operatorUserId'] = $request->operatorUserId;
        }
        if (!Utils::isUnset($request->reportContent)) {
            $body['reportContent'] = $request->reportContent;
        }
        if (!Utils::isUnset($request->reportFields)) {
            $body['reportFields'] = $request->reportFields;
        }
        if (!Utils::isUnset($request->subTasks)) {
            $body['subTasks'] = $request->subTasks;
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
            'action' => 'UpdateKanjianTask',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/bv/kanjian/tasks',
            'method' => 'PATCH',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateKanjianTaskResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新看鉴主任务
     *  *
     * @param UpdateKanjianTaskRequest $request UpdateKanjianTaskRequest
     *
     * @return UpdateKanjianTaskResponse UpdateKanjianTaskResponse
     */
    public function updateKanjianTask($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateKanjianTaskHeaders([]);

        return $this->updateKanjianTaskWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 更新录制计划
     *  *
     * @param UpdateRecordingScheduleRequest $request UpdateRecordingScheduleRequest
     * @param UpdateRecordingScheduleHeaders $headers UpdateRecordingScheduleHeaders
     * @param RuntimeOptions                 $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateRecordingScheduleResponse UpdateRecordingScheduleResponse
     */
    public function updateRecordingScheduleWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->endTime)) {
            $body['endTime'] = $request->endTime;
        }
        if (!Utils::isUnset($request->startTime)) {
            $body['startTime'] = $request->startTime;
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
            'action' => 'UpdateRecordingSchedule',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/devices/recording/schedules',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateRecordingScheduleResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 更新录制计划
     *  *
     * @param UpdateRecordingScheduleRequest $request UpdateRecordingScheduleRequest
     *
     * @return UpdateRecordingScheduleResponse UpdateRecordingScheduleResponse
     */
    public function updateRecordingSchedule($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateRecordingScheduleHeaders([]);

        return $this->updateRecordingScheduleWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 修改服务记录
     *  *
     * @param UpdateServiceRecordRequest $request UpdateServiceRecordRequest
     * @param UpdateServiceRecordHeaders $headers UpdateServiceRecordHeaders
     * @param RuntimeOptions             $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateServiceRecordResponse UpdateServiceRecordResponse
     */
    public function updateServiceRecordWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->recordId)) {
            $body['recordId'] = $request->recordId;
        }
        if (!Utils::isUnset($request->sceneCode)) {
            $body['sceneCode'] = $request->sceneCode;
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
            'action' => 'UpdateServiceRecord',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service-records/update',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateServiceRecordResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 修改服务记录
     *  *
     * @param UpdateServiceRecordRequest $request UpdateServiceRecordRequest
     *
     * @return UpdateServiceRecordResponse UpdateServiceRecordResponse
     */
    public function updateServiceRecord($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateServiceRecordHeaders([]);

        return $this->updateServiceRecordWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 批量更新服务记录约束规则
     *  *
     * @param UpdateServiceRecordRestrictRequest $tmpReq  UpdateServiceRecordRestrictRequest
     * @param UpdateServiceRecordRestrictHeaders $headers UpdateServiceRecordRestrictHeaders
     * @param RuntimeOptions                     $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateServiceRecordRestrictResponse UpdateServiceRecordRestrictResponse
     */
    public function updateServiceRecordRestrictWithOptions($tmpReq, $headers, $runtime)
    {
        Utils::validateModel($tmpReq);
        $request = new UpdateServiceRecordRestrictShrinkRequest([]);
        OpenApiUtilClient::convert($tmpReq, $request);
        if (!Utils::isUnset($tmpReq->recordIds)) {
            $request->recordIdsShrink = OpenApiUtilClient::arrayToStringWithSpecifiedStyle($tmpReq->recordIds, 'recordIds', 'json');
        }
        $query = [];
        if (!Utils::isUnset($request->action)) {
            $query['action'] = $request->action;
        }
        if (!Utils::isUnset($request->recordIdsShrink)) {
            $query['recordIds'] = $request->recordIdsShrink;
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
            'action' => 'UpdateServiceRecordRestrict',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service/batch-update-restrict',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateServiceRecordRestrictResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 批量更新服务记录约束规则
     *  *
     * @param UpdateServiceRecordRestrictRequest $request UpdateServiceRecordRestrictRequest
     *
     * @return UpdateServiceRecordRestrictResponse UpdateServiceRecordRestrictResponse
     */
    public function updateServiceRecordRestrict($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateServiceRecordRestrictHeaders([]);

        return $this->updateServiceRecordRestrictWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary 修改团队
     *  *
     * @param UpdateTeamRequest $request UpdateTeamRequest
     * @param UpdateTeamHeaders $headers UpdateTeamHeaders
     * @param RuntimeOptions    $runtime runtime options for this request RuntimeOptions
     *
     * @return UpdateTeamResponse UpdateTeamResponse
     */
    public function updateTeamWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->dialectCode)) {
            $body['dialectCode'] = $request->dialectCode;
        }
        if (!Utils::isUnset($request->name)) {
            $body['name'] = $request->name;
        }
        if (!Utils::isUnset($request->parentTeamCode)) {
            $body['parentTeamCode'] = $request->parentTeamCode;
        }
        if (!Utils::isUnset($request->sceneCodes)) {
            $body['sceneCodes'] = $request->sceneCodes;
        }
        if (!Utils::isUnset($request->teamCode)) {
            $body['teamCode'] = $request->teamCode;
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
            'action' => 'UpdateTeam',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/teams',
            'method' => 'PUT',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return UpdateTeamResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary 修改团队
     *  *
     * @param UpdateTeamRequest $request UpdateTeamRequest
     *
     * @return UpdateTeamResponse UpdateTeamResponse
     */
    public function updateTeam($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new UpdateTeamHeaders([]);

        return $this->updateTeamWithOptions($request, $headers, $runtime);
    }

    /**
     * @summary asr离线任务
     *  *
     * @param VideoCustomerSplitRequest $request VideoCustomerSplitRequest
     * @param VideoCustomerSplitHeaders $headers VideoCustomerSplitHeaders
     * @param RuntimeOptions            $runtime runtime options for this request RuntimeOptions
     *
     * @return VideoCustomerSplitResponse VideoCustomerSplitResponse
     */
    public function videoCustomerSplitWithOptions($request, $headers, $runtime)
    {
        Utils::validateModel($request);
        $body = [];
        if (!Utils::isUnset($request->customer)) {
            $body['customer'] = $request->customer;
        }
        if (!Utils::isUnset($request->segmentId)) {
            $body['segmentId'] = $request->segmentId;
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
            'action' => 'VideoCustomerSplit',
            'version' => 'dvi_1.0',
            'protocol' => 'HTTP',
            'pathname' => '/v1.0/dvi/service/audiosplit',
            'method' => 'POST',
            'authType' => 'AK',
            'style' => 'ROA',
            'reqBodyType' => 'none',
            'bodyType' => 'json',
        ]);

        return VideoCustomerSplitResponse::fromMap($this->execute($params, $req, $runtime));
    }

    /**
     * @summary asr离线任务
     *  *
     * @param VideoCustomerSplitRequest $request VideoCustomerSplitRequest
     *
     * @return VideoCustomerSplitResponse VideoCustomerSplitResponse
     */
    public function videoCustomerSplit($request)
    {
        $runtime = new RuntimeOptions([]);
        $headers = new VideoCustomerSplitHeaders([]);

        return $this->videoCustomerSplitWithOptions($request, $headers, $runtime);
    }
}
