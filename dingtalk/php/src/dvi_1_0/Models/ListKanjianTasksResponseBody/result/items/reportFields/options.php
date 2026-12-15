<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\ListKanjianTasksResponseBody\result\items\reportFields;

use AlibabaCloud\Tea\Model;

class options extends Model
{
    /**
     * @example 每位顾客进店都有打招呼
     *
     * @var string
     */
    public $description;

    /**
     * @example 已迎宾
     *
     * @var string
     */
    public $name;
    protected $_name = [
        'description' => 'description',
        'name' => 'name',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->description) {
            $res['description'] = $this->description;
        }
        if (null !== $this->name) {
            $res['name'] = $this->name;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return options
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['description'])) {
            $model->description = $map['description'];
        }
        if (isset($map['name'])) {
            $model->name = $map['name'];
        }

        return $model;
    }
}
