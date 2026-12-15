<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vnotable_1_0\Models;

use AlibabaCloud\Tea\Model;

class CreateExportTaskRequest extends Model
{
    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $format;

    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $scope;

    /**
     * @var string
     */
    public $tableId;

    /**
     * @var string
     */
    public $viewId;

    /**
     * @description This parameter is required.
     *
     * @example union_id
     *
     * @var string
     */
    public $operatorId;
    protected $_name = [
        'format' => 'format',
        'scope' => 'scope',
        'tableId' => 'tableId',
        'viewId' => 'viewId',
        'operatorId' => 'operatorId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->format) {
            $res['format'] = $this->format;
        }
        if (null !== $this->scope) {
            $res['scope'] = $this->scope;
        }
        if (null !== $this->tableId) {
            $res['tableId'] = $this->tableId;
        }
        if (null !== $this->viewId) {
            $res['viewId'] = $this->viewId;
        }
        if (null !== $this->operatorId) {
            $res['operatorId'] = $this->operatorId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return CreateExportTaskRequest
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['format'])) {
            $model->format = $map['format'];
        }
        if (isset($map['scope'])) {
            $model->scope = $map['scope'];
        }
        if (isset($map['tableId'])) {
            $model->tableId = $map['tableId'];
        }
        if (isset($map['viewId'])) {
            $model->viewId = $map['viewId'];
        }
        if (isset($map['operatorId'])) {
            $model->operatorId = $map['operatorId'];
        }

        return $model;
    }
}
