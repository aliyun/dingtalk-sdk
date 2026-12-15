<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vdvi_1_0\Models\GetKanjianRecordResponseBody\result;

use AlibabaCloud\Tea\Model;

class fields extends Model
{
    /**
     * @example f1
     *
     * @var string
     */
    public $id;

    /**
     * @example 迎宾情况
     *
     * @var string
     */
    public $label;

    /**
     * @var bool
     */
    public $listVisible;

    /**
     * @example FILLED
     *
     * @var string
     */
    public $status;

    /**
     * @example single_select
     *
     * @var string
     */
    public $type;

    /**
     * @var mixed
     */
    public $value;
    protected $_name = [
        'id' => 'id',
        'label' => 'label',
        'listVisible' => 'listVisible',
        'status' => 'status',
        'type' => 'type',
        'value' => 'value',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->id) {
            $res['id'] = $this->id;
        }
        if (null !== $this->label) {
            $res['label'] = $this->label;
        }
        if (null !== $this->listVisible) {
            $res['listVisible'] = $this->listVisible;
        }
        if (null !== $this->status) {
            $res['status'] = $this->status;
        }
        if (null !== $this->type) {
            $res['type'] = $this->type;
        }
        if (null !== $this->value) {
            $res['value'] = $this->value;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return fields
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['id'])) {
            $model->id = $map['id'];
        }
        if (isset($map['label'])) {
            $model->label = $map['label'];
        }
        if (isset($map['listVisible'])) {
            $model->listVisible = $map['listVisible'];
        }
        if (isset($map['status'])) {
            $model->status = $map['status'];
        }
        if (isset($map['type'])) {
            $model->type = $map['type'];
        }
        if (isset($map['value'])) {
            $model->value = $map['value'];
        }

        return $model;
    }
}
