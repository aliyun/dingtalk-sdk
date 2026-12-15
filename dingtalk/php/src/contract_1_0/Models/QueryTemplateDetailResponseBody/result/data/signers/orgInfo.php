<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\signers;

use AlibabaCloud\Tea\Model;

class orgInfo extends Model
{
    /**
     * @description 固定企业签署方主体 ID，可为空。
     *
     * @var string
     */
    public $companyId;

    /**
     * @description 固定企业签署方名称。
     *
     * @var string
     */
    public $orgName;
    protected $_name = [
        'companyId' => 'companyId',
        'orgName' => 'orgName',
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

        return $res;
    }

    /**
     * @param array $map
     *
     * @return orgInfo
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

        return $model;
    }
}
