<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models;

use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserCustomFieldsRequest\extAttrs;
use AlibabaCloud\Tea\Model;

class UpdateUserCustomFieldsRequest extends Model
{
    /**
     * @description This parameter is required.
     *
     * @var extAttrs[]
     */
    public $extAttrs;

    /**
     * @var int
     */
    public $extAttrsUpdateMode;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $userId;
    protected $_name = [
        'extAttrs' => 'extAttrs',
        'extAttrsUpdateMode' => 'extAttrsUpdateMode',
        'userId' => 'userId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->extAttrs) {
            $res['extAttrs'] = [];
            if (null !== $this->extAttrs && \is_array($this->extAttrs)) {
                $n = 0;
                foreach ($this->extAttrs as $item) {
                    $res['extAttrs'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->extAttrsUpdateMode) {
            $res['extAttrsUpdateMode'] = $this->extAttrsUpdateMode;
        }
        if (null !== $this->userId) {
            $res['userId'] = $this->userId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return UpdateUserCustomFieldsRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['extAttrs'])) {
            if (!empty($map['extAttrs'])) {
                $model->extAttrs = [];
                $n = 0;
                foreach ($map['extAttrs'] as $item) {
                    $model->extAttrs[$n++] = null !== $item ? extAttrs::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['extAttrsUpdateMode'])) {
            $model->extAttrsUpdateMode = $map['extAttrsUpdateMode'];
        }
        if (isset($map['userId'])) {
            $model->userId = $map['userId'];
        }

        return $model;
    }
}
