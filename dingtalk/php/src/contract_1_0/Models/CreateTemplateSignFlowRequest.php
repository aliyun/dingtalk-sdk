<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models;

use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\fillerAssignments;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\prefillData;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\signerAssignments;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\signFlowConfig;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\signFlowInitiator;
use AlibabaCloud\Tea\Model;

class CreateTemplateSignFlowRequest extends Model
{
    /**
     * @description 组织内唯一的业务流程幂等键。
     *
     * This parameter is required.
     *
     * @var string
     */
    public $bizFlowId;

    /**
     * @description 企业ID（非必填，未传时从系统参数 orgId 转换获取）
     *
     * @var string
     */
    public $corpId;

    /**
     * @description 按 fillerId 分配动态填写方；固定填写方和发起人本人不允许通过该参数替换身份。
     *
     * @var fillerAssignments[]
     */
    public $fillerAssignments;

    /**
     * @description 普通控件预填。某填写方有任意预填时必须显式覆盖该方全部必填控件，其任务记为 SKIPPED；不支持表格组。
     *
     * @var prefillData[]
     */
    public $prefillData;

    /**
     * @description 请求ID（非必填，用于链路追踪。未传时由服务端自动生成）
     *
     * @var string
     */
    public $requestId;

    /**
     * @description 名称规则为 SPECIFIED_AT_USE 时必须传入名称。
     *
     * @var signFlowConfig
     */
    public $signFlowConfig;

    /**
     * @description 实际发起人。
     *
     * This parameter is required.
     *
     * @var signFlowInitiator
     */
    public $signFlowInitiator;

    /**
     * @description 按 signerId 分配动态签署方；固定签署方身份继承模板。
     *
     * @var signerAssignments[]
     */
    public $signerAssignments;

    /**
     * @description 模板 ID。
     *
     * This parameter is required.
     *
     * @var string
     */
    public $templateId;

    /**
     * @description 操作人userId（非必填，用于日志追踪）
     *
     * @var string
     */
    public $userId;

    /**
     * @description 调用方读取到的当前发布版本 ID。
     *
     * This parameter is required.
     *
     * @var string
     */
    public $versionId;
    protected $_name = [
        'bizFlowId' => 'bizFlowId',
        'corpId' => 'corpId',
        'fillerAssignments' => 'fillerAssignments',
        'prefillData' => 'prefillData',
        'requestId' => 'requestId',
        'signFlowConfig' => 'signFlowConfig',
        'signFlowInitiator' => 'signFlowInitiator',
        'signerAssignments' => 'signerAssignments',
        'templateId' => 'templateId',
        'userId' => 'userId',
        'versionId' => 'versionId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizFlowId) {
            $res['bizFlowId'] = $this->bizFlowId;
        }
        if (null !== $this->corpId) {
            $res['corpId'] = $this->corpId;
        }
        if (null !== $this->fillerAssignments) {
            $res['fillerAssignments'] = [];
            if (null !== $this->fillerAssignments && \is_array($this->fillerAssignments)) {
                $n = 0;
                foreach ($this->fillerAssignments as $item) {
                    $res['fillerAssignments'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->prefillData) {
            $res['prefillData'] = [];
            if (null !== $this->prefillData && \is_array($this->prefillData)) {
                $n = 0;
                foreach ($this->prefillData as $item) {
                    $res['prefillData'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->requestId) {
            $res['requestId'] = $this->requestId;
        }
        if (null !== $this->signFlowConfig) {
            $res['signFlowConfig'] = null !== $this->signFlowConfig ? $this->signFlowConfig->toMap() : null;
        }
        if (null !== $this->signFlowInitiator) {
            $res['signFlowInitiator'] = null !== $this->signFlowInitiator ? $this->signFlowInitiator->toMap() : null;
        }
        if (null !== $this->signerAssignments) {
            $res['signerAssignments'] = [];
            if (null !== $this->signerAssignments && \is_array($this->signerAssignments)) {
                $n = 0;
                foreach ($this->signerAssignments as $item) {
                    $res['signerAssignments'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->templateId) {
            $res['templateId'] = $this->templateId;
        }
        if (null !== $this->userId) {
            $res['userId'] = $this->userId;
        }
        if (null !== $this->versionId) {
            $res['versionId'] = $this->versionId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return CreateTemplateSignFlowRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['bizFlowId'])) {
            $model->bizFlowId = $map['bizFlowId'];
        }
        if (isset($map['corpId'])) {
            $model->corpId = $map['corpId'];
        }
        if (isset($map['fillerAssignments'])) {
            if (!empty($map['fillerAssignments'])) {
                $model->fillerAssignments = [];
                $n = 0;
                foreach ($map['fillerAssignments'] as $item) {
                    $model->fillerAssignments[$n++] = null !== $item ? fillerAssignments::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['prefillData'])) {
            if (!empty($map['prefillData'])) {
                $model->prefillData = [];
                $n = 0;
                foreach ($map['prefillData'] as $item) {
                    $model->prefillData[$n++] = null !== $item ? prefillData::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['requestId'])) {
            $model->requestId = $map['requestId'];
        }
        if (isset($map['signFlowConfig'])) {
            $model->signFlowConfig = signFlowConfig::fromMap($map['signFlowConfig']);
        }
        if (isset($map['signFlowInitiator'])) {
            $model->signFlowInitiator = signFlowInitiator::fromMap($map['signFlowInitiator']);
        }
        if (isset($map['signerAssignments'])) {
            if (!empty($map['signerAssignments'])) {
                $model->signerAssignments = [];
                $n = 0;
                foreach ($map['signerAssignments'] as $item) {
                    $model->signerAssignments[$n++] = null !== $item ? signerAssignments::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['templateId'])) {
            $model->templateId = $map['templateId'];
        }
        if (isset($map['userId'])) {
            $model->userId = $map['userId'];
        }
        if (isset($map['versionId'])) {
            $model->versionId = $map['versionId'];
        }

        return $model;
    }
}
