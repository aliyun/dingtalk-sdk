<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowResponseBody\result;

use AlibabaCloud\Tea\Model;

class data extends Model
{
    /**
     * @description 调用方业务流程 ID。
     *
     * @var string
     */
    public $bizFlowId;

    /**
     * @description 模板所属主体 ID。
     *
     * @var string
     */
    public $companyId;

    /**
     * @description 流程创建时间，毫秒。
     *
     * @var int
     */
    public $createTime;

    /**
     * @description 签署流程 ID。
     *
     * @var string
     */
    public $signFlowId;

    /**
     * @description 首次创建固定返回 filling；相同 bizFlowId 重试时返回已有流程的当前状态。
     *
     * @var string
     */
    public $signFlowStatus;

    /**
     * @description 模板 ID。
     *
     * @var string
     */
    public $templateId;

    /**
     * @description 实际使用版本 ID。
     *
     * @var string
     */
    public $versionId;
    protected $_name = [
        'bizFlowId' => 'bizFlowId',
        'companyId' => 'companyId',
        'createTime' => 'createTime',
        'signFlowId' => 'signFlowId',
        'signFlowStatus' => 'signFlowStatus',
        'templateId' => 'templateId',
        'versionId' => 'versionId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizFlowId) {
            $res['bizFlowId'] = $this->bizFlowId;
        }
        if (null !== $this->companyId) {
            $res['companyId'] = $this->companyId;
        }
        if (null !== $this->createTime) {
            $res['createTime'] = $this->createTime;
        }
        if (null !== $this->signFlowId) {
            $res['signFlowId'] = $this->signFlowId;
        }
        if (null !== $this->signFlowStatus) {
            $res['signFlowStatus'] = $this->signFlowStatus;
        }
        if (null !== $this->templateId) {
            $res['templateId'] = $this->templateId;
        }
        if (null !== $this->versionId) {
            $res['versionId'] = $this->versionId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return data
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['bizFlowId'])) {
            $model->bizFlowId = $map['bizFlowId'];
        }
        if (isset($map['companyId'])) {
            $model->companyId = $map['companyId'];
        }
        if (isset($map['createTime'])) {
            $model->createTime = $map['createTime'];
        }
        if (isset($map['signFlowId'])) {
            $model->signFlowId = $map['signFlowId'];
        }
        if (isset($map['signFlowStatus'])) {
            $model->signFlowStatus = $map['signFlowStatus'];
        }
        if (isset($map['templateId'])) {
            $model->templateId = $map['templateId'];
        }
        if (isset($map['versionId'])) {
            $model->versionId = $map['versionId'];
        }

        return $model;
    }
}
