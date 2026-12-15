<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data;

use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\signers\orgInfo;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\signers\signerInfo;
use AlibabaCloud\Tea\Model;

class signers extends Model
{
    /**
     * @description 模板允许的企业印章类型。
     *
     * @var string[]
     */
    public $availableOrgSealTypes;

    /**
     * @description 模板允许的个人签名类型。
     *
     * @var string[]
     */
    public $availablePsnSealTypes;

    /**
     * @description 固定企业信息。
     *
     * @var orgInfo
     */
    public $orgInfo;

    /**
     * @description 签署顺序。
     *
     * @var int
     */
    public $signOrder;

    /**
     * @description FIXED_SIGNER / SPECIFIED_AT_USE。
     *
     * @var string
     */
    public $signerConfigType;

    /**
     * @description 签署方 ID。
     *
     * @var string
     */
    public $signerId;

    /**
     * @description 固定个人或经办人信息，手机号脱敏。
     *
     * @var signerInfo
     */
    public $signerInfo;

    /**
     * @description PERSONAL / ORGANIZATION。
     *
     * @var string
     */
    public $signerType;
    protected $_name = [
        'availableOrgSealTypes' => 'availableOrgSealTypes',
        'availablePsnSealTypes' => 'availablePsnSealTypes',
        'orgInfo' => 'orgInfo',
        'signOrder' => 'signOrder',
        'signerConfigType' => 'signerConfigType',
        'signerId' => 'signerId',
        'signerInfo' => 'signerInfo',
        'signerType' => 'signerType',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->availableOrgSealTypes) {
            $res['availableOrgSealTypes'] = $this->availableOrgSealTypes;
        }
        if (null !== $this->availablePsnSealTypes) {
            $res['availablePsnSealTypes'] = $this->availablePsnSealTypes;
        }
        if (null !== $this->orgInfo) {
            $res['orgInfo'] = null !== $this->orgInfo ? $this->orgInfo->toMap() : null;
        }
        if (null !== $this->signOrder) {
            $res['signOrder'] = $this->signOrder;
        }
        if (null !== $this->signerConfigType) {
            $res['signerConfigType'] = $this->signerConfigType;
        }
        if (null !== $this->signerId) {
            $res['signerId'] = $this->signerId;
        }
        if (null !== $this->signerInfo) {
            $res['signerInfo'] = null !== $this->signerInfo ? $this->signerInfo->toMap() : null;
        }
        if (null !== $this->signerType) {
            $res['signerType'] = $this->signerType;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return signers
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['availableOrgSealTypes'])) {
            if (!empty($map['availableOrgSealTypes'])) {
                $model->availableOrgSealTypes = $map['availableOrgSealTypes'];
            }
        }
        if (isset($map['availablePsnSealTypes'])) {
            if (!empty($map['availablePsnSealTypes'])) {
                $model->availablePsnSealTypes = $map['availablePsnSealTypes'];
            }
        }
        if (isset($map['orgInfo'])) {
            $model->orgInfo = orgInfo::fromMap($map['orgInfo']);
        }
        if (isset($map['signOrder'])) {
            $model->signOrder = $map['signOrder'];
        }
        if (isset($map['signerConfigType'])) {
            $model->signerConfigType = $map['signerConfigType'];
        }
        if (isset($map['signerId'])) {
            $model->signerId = $map['signerId'];
        }
        if (isset($map['signerInfo'])) {
            $model->signerInfo = signerInfo::fromMap($map['signerInfo']);
        }
        if (isset($map['signerType'])) {
            $model->signerType = $map['signerType'];
        }

        return $model;
    }
}
