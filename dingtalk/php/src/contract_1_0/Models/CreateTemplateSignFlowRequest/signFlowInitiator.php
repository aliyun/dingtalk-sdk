<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest;

use AlibabaCloud\Tea\Model;

class signFlowInitiator extends Model
{
    /**
     * @description 可选；传入时必须与模板所属主体 ID 一致。
     *
     * @var string
     */
    public $companyId;

    /**
     * @description 可选；传入时必须与模板所属主体名称一致。
     *
     * @var string
     */
    public $orgName;

    /**
     * @description 经办人/个人发起方的 OA 员工 UserID（必填）
     *
     * This parameter is required.
     *
     * @var string
     */
    public $userId;
    protected $_name = [
        'companyId' => 'companyId',
        'orgName' => 'orgName',
        'userId' => 'userId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->companyId) {
            $res['companyId'] = $this->companyId;
        }
        if (null !== $this->orgName) {
            $res['orgName'] = $this->orgName;
        }
        if (null !== $this->userId) {
            $res['userId'] = $this->userId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return signFlowInitiator
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['companyId'])) {
            $model->companyId = $map['companyId'];
        }
        if (isset($map['orgName'])) {
            $model->orgName = $map['orgName'];
        }
        if (isset($map['userId'])) {
            $model->userId = $map['userId'];
        }

        return $model;
    }
}
