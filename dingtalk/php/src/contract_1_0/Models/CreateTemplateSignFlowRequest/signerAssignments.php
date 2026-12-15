<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest;

use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\signerAssignments\orgInfo;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\signerAssignments\signerInfo;
use AlibabaCloud\Tea\Model;

class signerAssignments extends Model
{
    /**
     * @description 调用方签署任务业务 ID。
     *
     * @var string
     */
    public $bizTaskId;

    /**
     * @description 动态企业签署方必填 orgName；可选 companyId 必须与 orgName 匹配。
     *
     * @var orgInfo
     */
    public $orgInfo;

    /**
     * @description 模板签署方 ID。
     *
     * @var string
     */
    public $signerId;

    /**
     * @description 动态签署方必填；OA userId 与 psnMobile + psnName 二选一。
     *
     * @var signerInfo
     */
    public $signerInfo;
    protected $_name = [
        'bizTaskId' => 'bizTaskId',
        'orgInfo' => 'orgInfo',
        'signerId' => 'signerId',
        'signerInfo' => 'signerInfo',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->bizTaskId) {
            $res['bizTaskId'] = $this->bizTaskId;
        }
        if (null !== $this->orgInfo) {
            $res['orgInfo'] = null !== $this->orgInfo ? $this->orgInfo->toMap() : null;
        }
        if (null !== $this->signerId) {
            $res['signerId'] = $this->signerId;
        }
        if (null !== $this->signerInfo) {
            $res['signerInfo'] = null !== $this->signerInfo ? $this->signerInfo->toMap() : null;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return signerAssignments
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['bizTaskId'])) {
            $model->bizTaskId = $map['bizTaskId'];
        }
        if (isset($map['orgInfo'])) {
            $model->orgInfo = orgInfo::fromMap($map['orgInfo']);
        }
        if (isset($map['signerId'])) {
            $model->signerId = $map['signerId'];
        }
        if (isset($map['signerInfo'])) {
            $model->signerInfo = signerInfo::fromMap($map['signerInfo']);
        }

        return $model;
    }
}
