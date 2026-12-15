<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vmicro_app_1_0\Models\ListAppPermissionsResponseBody\result;

use AlibabaCloud\Tea\Model;

class permissions extends Model
{
    /**
     * @var mixed[]
     */
    public $dataScope;

    /**
     * @var string
     */
    public $permissionCode;

    /**
     * @var string
     */
    public $permissionInfo;

    /**
     * @var string
     */
    public $permissionType;
    protected $_name = [
        'dataScope' => 'dataScope',
        'permissionCode' => 'permissionCode',
        'permissionInfo' => 'permissionInfo',
        'permissionType' => 'permissionType',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->dataScope) {
            $res['dataScope'] = $this->dataScope;
        }
        if (null !== $this->permissionCode) {
            $res['permissionCode'] = $this->permissionCode;
        }
        if (null !== $this->permissionInfo) {
            $res['permissionInfo'] = $this->permissionInfo;
        }
        if (null !== $this->permissionType) {
            $res['permissionType'] = $this->permissionType;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return permissions
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['dataScope'])) {
            $model->dataScope = $map['dataScope'];
        }
        if (isset($map['permissionCode'])) {
            $model->permissionCode = $map['permissionCode'];
        }
        if (isset($map['permissionInfo'])) {
            $model->permissionInfo = $map['permissionInfo'];
        }
        if (isset($map['permissionType'])) {
            $model->permissionType = $map['permissionType'];
        }

        return $model;
    }
}
