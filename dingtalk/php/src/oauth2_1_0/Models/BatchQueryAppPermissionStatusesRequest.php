<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Voauth2_1_0\Models;

use AlibabaCloud\Tea\Model;

class BatchQueryAppPermissionStatusesRequest extends Model
{
    /**
     * @description This parameter is required.
     *
     * @var string[]
     */
    public $permissionCodes;
    protected $_name = [
        'permissionCodes' => 'permissionCodes',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->permissionCodes) {
            $res['permissionCodes'] = $this->permissionCodes;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return BatchQueryAppPermissionStatusesRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['permissionCodes'])) {
            if (!empty($map['permissionCodes'])) {
                $model->permissionCodes = $map['permissionCodes'];
            }
        }

        return $model;
    }
}
