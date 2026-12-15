<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QuerySignFlowDetailResponseBody\result\data\fillTasks;

use AlibabaCloud\Tea\Model;

class fillerInfo extends Model
{
    /**
     * @description 脱敏手机号，可为空。
     *
     * @var string
     */
    public $psnMobile;

    /**
     * @description 填写人姓名，可为空。
     *
     * @var string
     */
    public $psnName;

    /**
     * @description OA 员工 userId，可为空。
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
     * @return fillerInfo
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
