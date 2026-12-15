<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\signers;

use AlibabaCloud\Tea\Model;

class signerInfo extends Model
{
    /**
     * @description 固定签署人或经办人的脱敏手机号。
     *
     * @var string
     */
    public $psnMobile;

    /**
     * @description 固定签署人或经办人的姓名。
     *
     * @var string
     */
    public $psnName;

    /**
     * @description OA 员工 userId，未提供时为空。
     *
     * @var string
     */
    public $userId;
    protected $_name = [
        'psnMobile' => 'psnMobile',
        'psnName' => 'psnName',
        'userId' => 'userId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->psnMobile) {
            $res['psnMobile'] = $this->psnMobile;
        }
        if (null !== $this->psnName) {
            $res['psnName'] = $this->psnName;
        }
        if (null !== $this->userId) {
            $res['userId'] = $this->userId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return signerInfo
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['psnMobile'])) {
            $model->psnMobile = $map['psnMobile'];
        }
        if (isset($map['psnName'])) {
            $model->psnName = $map['psnName'];
        }
        if (isset($map['userId'])) {
            $model->userId = $map['userId'];
        }

        return $model;
    }
}
